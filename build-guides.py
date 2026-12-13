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

Nothing here is from a lead-generation aggregator. If a figure cannot be
read from a government or survey primary source, it does not go on a page.

Run:  python build-guides.py
Writes: _dist/guides/*.html, _dist/guides/index.html, _dist/sitemap.xml
"""

import io, os, re, datetime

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


def newest_reviewed():
    """The index and the sitemap describe the whole library, so they carry the
    most recent review date in it, not the oldest."""
    return max(reviewed_iso(g) for g in GUIDES)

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
    "partB_deductible": "$283",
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
    "hfs_ltc_rule_changes": ('Illinois HFS \u2014 Long Term Care: Changes Made to Administrative Rules',
                             'https://hfs.illinois.gov/medicalproviders/ltss/ltc/changes.html'),
    "hfs_ltss_ltc": ('Illinois HFS \u2014 Long Term Services and Supports',
                     'https://hfs.illinois.gov/medicalproviders/ltss/ltc.html'),
    "hfs_3195_form": ('Illinois HFS \u2014 HFS 3195, Irrevocable Assignment of Benefits of Life Insurance Policy (form, R-10-23, PDF)',
                      'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/hfs3195.pdf'),
    "carescout": ('CareScout 2025 Cost of Care Survey, published 2026',
                  'https://assets.carescout.com/x/5c90319b6a/298701.pdf'),
    "mcosts": ('Medicare.gov — Medicare costs',
               'https://www.medicare.gov/basics/costs/medicare-costs'),
    "msnf": ('Medicare.gov — Skilled nursing facility (SNF) care',
             'https://www.medicare.gov/coverage/skilled-nursing-facility-snf-care'),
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
    "idph_llcs_lookup": ('Illinois Department of Public Health \u2014 Facility Lookup (Assisted Living/Shared Housing Establishment), read 5 Dec 2026',
                         'https://llcs.dph.illinois.gov/s/facility-lookup'),
    "idph_al_div": ('Illinois Department of Public Health \u2014 Assisted Living',
                    'https://dph.illinois.gov/topics-services/health-care-regulation/assisted-living.html'),
    "idph": ('Illinois Department of Public Health — Health Care Report Card',
             'https://healthcarereportcard.illinois.gov/'),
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
    "idoa_ombudsman": ('Illinois Department on Aging — Long-Term Care Ombudsman Program',
                       'https://ilaging.illinois.gov/programs/ltcombudsman.html'),
    "idoa_ombudsman_contact": ('Illinois Department on Aging — Office of the State Long-Term Care Ombudsman, contact information',
                               'https://ilaging.illinois.gov/programs/ltcombudsman/contact-information--office-of-the-state-long-term-care-ombudsma.html'),
    "idph_ccr": ('Illinois Department of Public Health — Health care facility complaints',
                'https://dph.illinois.gov/topics-services/health-care-regulation/complaints.html'),
    "hfs_estate_guide": ('Illinois HFS — Guide to the Medicaid Estate Recovery Program',
                        'https://hfs.illinois.gov/medicalclients/medicaidestaterecovery/guidetothemedicaidestaterecoveryprogram.html'),
    "hfs_estate_faq": ('Illinois HFS — Medicaid Estate Recovery, Frequently Asked Questions',
                       'https://hfs.illinois.gov/medicalclients/medicaidestaterecovery/faqs.html'),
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
    "va_ltc_new": ('VA.gov — Long-term care',
                   'https://www.va.gov/health-care/about-va-health-benefits/long-term-care/'),
    "va_clc": ('VA.gov — VA Community Living Centers',
              'https://www.va.gov/geriatrics/pages/VA_Community_Living_Centers.asp'),
    "va_respite": ('VA.gov — Respite Care',
                  'https://www.va.gov/geriatrics/pages/Respite_Care.asp'),
    "va_ltc_overview": ('VA.gov — VA Long Term Care Services',
                        'https://www.va.gov/geriatrics/pages/VA_Long_Term_Care_Services.asp'),
    "idph_vet_homes": ("Illinois Department of Public Health — Veterans' Homes",
                       'https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/veterans-homes.html'),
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
    "mmsp": ('Medicare.gov — Medicare Savings Programs',
             'https://www.medicare.gov/medicare-savings-programs'),
    "ilaging_msp_chart": ('Illinois Department on Aging — 2026 Medicare Savings Programs chart (QMB, SLMB, QI-1)',
                         'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/ship/documents/medicare-savings-program-chart.pdf'),
    "hfs_qmb": ('Illinois HFS — Qualified Medicare Beneficiary (QMB) Program brochure (HFS 3352)',
               'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3352.html'),
    "idph_adv_directives": ('Illinois Department of Public Health — Advance Directives',
                            'https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/advance-directives.html'),
    "ilaging_adv_directives": ('Illinois Department on Aging — Advance Directives',
                               'https://ilaging.illinois.gov/aboutus/legal-adv-directives.html'),
    "ilaging_legal_assistance": ('Illinois Department on Aging — Legal Assistance',
                                 'https://ilaging.illinois.gov/programs/legalassistance.html'),
    "idoa_benefit_access": ('Illinois Department on Aging — Benefit Access Program',
                            'https://ilaging.illinois.gov/benefitsaccess.html'),
    "idoa_benefit_access_faq": ('Illinois Department on Aging — Benefit Access, Eligibility and Frequently Asked Questions',
                                'https://ilaging.illinois.gov/benefitsaccess/eligibility-20and-20frequently-asked-questions.html'),
    "idoa_benefit_access_ridefree": ('Illinois Department on Aging — Benefit Access, Ride Free Transit Benefit',
                                     'https://ilaging.illinois.gov/benefitsaccess/ride-free-transit-benefit.html'),
    "idoa_nutrition": ('Illinois Department on Aging — Senior Nutrition Program',
                       'https://ilaging.illinois.gov/programs/nutrition.html'),
    "idoa_aaa": ('Illinois Department on Aging — Area Agencies on Aging',
                'https://ilaging.illinois.gov/forprofessionals/areaagenciesonaging.html'),
    "idoa_aps_program": ('Illinois Department on Aging — Adult Protective Services (APS)',
                        'https://ilaging.illinois.gov/programs/adult-protective-services-aps-.html'),
    "idoa_aps_definitions": ('Illinois Department on Aging — APS Definitions',
                            'https://ilaging.illinois.gov/protectionadvocacy/aps-definitions.html'),
    "idoa_aps_abuse": ('Illinois Department on Aging — Abuse, Neglect and Exploitation',
                       'https://ilaging.illinois.gov/protectionadvocacy/abuse.html'),
    "idoa_engage": ('Illinois Department on Aging — Engage2Change (what happens after a report)',
                    'https://ilaging.illinois.gov/engage.html'),
    "idoa_resident_rights_brochure": ('Illinois Department on Aging — "Residents’ Rights '
                                      'for People in Long-Term Care Facilities" (brochure, printed 9/25)',
                                      'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/resources/'
                                      'newsandpublications/publications/documents/ltc-resrights.pdf'),
    "mccm": ('Medicare.gov — Chronic care management services',
             'https://www.medicare.gov/coverage/chronic-care-management-services'),
    "macp": ('Medicare.gov — Advance care planning',
             'https://www.medicare.gov/coverage/advance-care-planning'),
    "mhha": ('Medicare.gov — Home health services',
             'https://www.medicare.gov/coverage/home-health-services'),
    "va_pcafc": ('VA.gov — Program of Comprehensive Assistance for Family Caregivers',
                'https://www.va.gov/family-and-caregiver-benefits/health-and-disability/comprehensive-assistance-for-family-caregivers/'),
    "va_pgcss": ('VA.gov — The Program of General Caregiver Support Services',
                'https://www.va.gov/the-program-of-general-caregiver-support-services/'),
    "va_caregiver_compare": ('VA.gov — How are the 2 VA caregiver support programs different?',
                'https://www.va.gov/resources/how-are-the-2-va-caregiver-support-programs-different/'),
    "va_caregiver_benefits": ('VA.gov — Family and caregiver benefits',
                'https://www.va.gov/family-and-caregiver-benefits/'),
    "hfs_pace": ('Illinois HFS — Program of All-Inclusive Care for the Elderly (PACE)',
                'https://hfs.illinois.gov/medicalproviders/pace.html'),
    "hfs_pace_zip": ('Illinois HFS — PACE zip code search',
                'https://hfs.illinois.gov/medicalproviders/pace/zipsearch.html'),
    "hfs_pace_orgs": ('Illinois HFS — Designated PACE Organizations',
                'https://hfs.illinois.gov/medicalproviders/pace/designatedpaceorganizations.html'),
    "mpace": ('Medicare.gov — PACE (Program of All-Inclusive Care for the Elderly)',
             'https://www.medicare.gov/health-drug-plans/health-plans/your-coverage-options/other-medicare-health-plans/PACE'),
    "idoa_inhome": ('Illinois Department on Aging — In-Home Care for Seniors',
                    'https://ilaging.illinois.gov/programs/caregiver/in-home-care.html'),
    "dph_hcwr": ('Illinois Department of Public Health — Health Care Worker Registry',
                'https://dph.illinois.gov/topics-services/health-care-regulation/health-care-worker-registry.html'),
    "dph_home_services_faq": ('Illinois Department of Public Health — Home Services Agency licensing FAQ',
                              'https://dph.illinois.gov/topics-services/health-care-regulation/health-care-facilities/home-services/faq.html'),
    "idoa_money_mgmt": ('Illinois Department on Aging — Money Management (Volunteer Money Management Program)',
                        'https://ilaging.illinois.gov/programs/money-mgmt.html'),
    "idoa_money_mgmt_sites": ('Illinois Department on Aging — Volunteer Money Management Program Site/Agency List (FY27, 22 October 2026)',
                              'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/programs/documents/ivmmp-programsitelist.pdf'),
    "idoa_hco": ('Illinois Department on Aging — The Home Care Ombudsman Program',
                'https://ilaging.illinois.gov/programs/ltcombudsman/the-home-care-ombudsman-program.html'),
    "extra_help": ('Medicare.gov — Costs for prescription drug coverage (Extra Help)',
                   'https://www.medicare.gov/basics/costs/help/drug-costs'),
    "msp_extra_help_link": ('Medicare.gov — Medicare Savings Programs',
                            'https://www.medicare.gov/basics/costs/help/medicare-savings-programs'),
    "va_phcbs_notice": ('VA.gov — VHA Notice 2024-01, Purchased Home and Community-Based Services Programs',
                        'https://www.va.gov/vhapublications/ViewPublication.asp?pub_ID=11687'),
    "va_hbpc": ('VA.gov — Home Based Primary Care',
               'https://www.va.gov/geriatrics/pages/Home_Based_Primary_Care.asp'),
    "va_hhha": ('VA.gov — Homemaker and Home Health Aide Care',
               'https://www.va.gov/geriatrics/pages/Homemaker_and_Home_Health_Aide_Care.asp'),
    "hfs_preadmission_notice": ('Illinois HFS Provider Notice, 4 April 2017 — '
                                'Pre-admission screening (PASRR and Determination of Need)',
                                'https://hfs.illinois.gov/medicalproviders/notices/notice.prn170404a.html'),
    "hfs_ltc_brochure": ('Illinois HFS — Long Term Care Services brochure (HFS 3191)',
                         'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3191.html'),
    "hfs_mmai_end": ('Illinois HFS — Medicare Medicaid Alignment Initiative (MMAI) End Date',
                     'https://hfs.illinois.gov/medicalproviders/cc/mmai.html'),
    "hfs_managedcare": ('Illinois HFS — Managed Care (for clients)',
                        'https://hfs.illinois.gov/medicalclients/managedcare.html'),
    "hfs_fide_enroll": ('Illinois HFS — How To Enroll in a FIDE SNP',
                        'https://hfs.illinois.gov/medicalproviders/cc/mmai/howtoenrollinafidesnp'),
    "hfs_fide_info": ('Illinois HFS — Fully Integrated Dual Eligible Special Needs Plans in Illinois',
                      'https://hfs.illinois.gov/medicalproviders/cc/mmai/fullyintegdesnpii.html'),
    "mdme_wheelchairs": ('Medicare.gov — Wheelchairs & scooters',
                        'https://www.medicare.gov/coverage/wheelchairs-scooters'),
    "mdme_hospitalbeds": ('Medicare.gov — Hospital beds',
                         'https://www.medicare.gov/coverage/hospital-beds'),
    "mdme_walkers": ('Medicare.gov — Walkers',
                     'https://www.medicare.gov/coverage/walkers'),
    "mdme_canes": ('Medicare.gov — Canes',
                  'https://www.medicare.gov/coverage/canes'),
    "mdme_commodes": ('Medicare.gov — Commode chairs',
                      'https://www.medicare.gov/coverage/commode-chairs'),
    "idph_al_itr_form": ('Illinois Department of Public Health — Assisted Living and '
                         'Shared Housing Involuntary Termination of Residency, Appeal '
                         'and Facility Representative Disclosure forms',
                         'https://dph.illinois.gov/content/dam/soi/en/web/idph/files/'
                         'forms/itrformwithhearingrequestrevised20200221.pdf'),
    "idoa_ltc_rights_page": ('Illinois Department on Aging — Residents’ Rights in '
                             'Long-Term Care Facilities',
                             'https://ilaging.illinois.gov/programs/ltcombudsman/'
                             'residents-rights-in-long-term-care-facilities1.html'),
    "medicare_nh_guide": ('Medicare.gov — Your Guide to Living in a Nursing Home '
                          '(publication 12217)',
                          'https://www.medicare.gov/publications/'
                          '12217-your-guide-to-living-in-a-nursing-home'),
    "cms_qso2514_nh": ('CMS — QSO-25-14-NH, Revised Long-Term Care Surveyor Guidance '
                       '(Admission Agreements, §483.15(a)(3))',
                       'https://www.cms.gov/files/document/qso-25-14-nh.pdf'),
    "medicare_fast_appeals": ('Medicare.gov — Fast appeals',
                              'https://www.medicare.gov/providers-services/'
                              'claims-appeals-complaints/appeals/fast-appeals'),
    "medicare_discharge_checklist": ('Medicare.gov — Your discharge planning checklist '
                                     '(publication 11376)',
                                     'https://www.medicare.gov/publications/'
                                     '11376-your-discharge-planning-checklist.pdf'),
    "oag_ltc_2025": ('Illinois Auditor General — Performance Audit of Medicaid Eligibility '
                     'Determinations for Long-Term Care (July 2025)',
                     'https://www.auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/'
                     'Performance-Audits/2025_Releases/25-Medicaid-LTC-Eligibility-Perf-Full.pdf'),
    "hfs_pe_notice_2023": ('Illinois HFS Provider Notice, 27 November 2023 — Long Term Care '
                           'facilities: Provisional Eligibility reimplemented',
                           'https://hfs.illinois.gov/medicalproviders/notices/notice.prn231127a.html'),
    "hfs_pe_faq": ('Illinois HFS — Provisional Eligibility Process, Questions and Answers',
                   'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/'
                   'provisionaleligibilityfaq9122018.pdf'),
    "hfs_3191": ('Illinois HFS — HFS 3191, Long Term Services & Information for Couples (brochure)',
                 'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3191.html'),
    "hfs_abe_ltc_faq": ('Illinois HFS — Frequently Asked Questions About Medicaid Eligibility '
                        'for Long Term Supports and Services',
                        'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/'
                        'ltc_faq.pdf'),
    "hfs_fed_medicaid_faq": ('Illinois HFS — How will Federal changes impact Medicaid?',
                             'https://hfs.illinois.gov/info/fedresctr/faqshowwillfedchimpactmedicaid.html'),
    "gac_fact_sheet": ('Illinois Guardianship and Advocacy Commission — Office of State Guardian, '
                       'Guardianship fact sheet',
                       'https://gac.illinois.gov/osg/guardianship-fact-sheet.html'),
    "gac_faq": ('Illinois Guardianship and Advocacy Commission — Frequently Asked Questions '
                'About Guardianship',
                'https://gac.illinois.gov/aboutus/guard-faq.html'),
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
    "medicare_nh_choosing": ('Medicare.gov — Your Guide to Choosing a Nursing Home or Other '
                             'Long-Term Services & Supports (publication 02174)',
                             'https://www.medicare.gov/care-compare/en/assets/resources/'
                             'nursing-home/02174-nursing-home-other-long-term-services.pdf'),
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
    "medicare_ltc_cov": ('Medicare.gov — Long-term care',
                         'https://www.medicare.gov/coverage/long-term-care'),
    "idoa_state_federal_book": ('Illinois Department on Aging — State & Federal Programs for '
                                'Older Adults (booklet, Rev. 07/26)',
                                'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/resources/'
                                'newsandpublications/publications/documents/state-federal_book.pdf'),
    "medicare_compare_om_ma": ('Medicare.gov — Compare Original Medicare & Medicare Advantage',
                               'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/your-coverage-options/compare-original-medicare-medicare-advantage'),
    "medicare_sep": ('Medicare.gov — Special Enrollment Periods',
                     'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/joining-a-plan/special-enrollment-periods'),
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
    "cms_appendix_pp": ('CMS — State Operations Manual, Appendix PP: Guidance to Surveyors '
                        'for Long Term Care Facilities (§483.15, Rev. 173, 11-22-17)',
                        'https://www.cms.gov/files/document/appendix-pp-guidance-surveyor-long-term-care-facilities.pdf'),
    "cms_appendix_pp_232": ('CMS — State Operations Manual, Appendix PP: Guidance to Surveyors '
                            'for Long Term Care Facilities (Rev. 232, issued 07-23-25)',
                            'https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/downloads/som107ap_pp_guidelines_ltcf.pdf'),
    "hfs_bedreserve_2012": ('Illinois HFS Provider Notice, 30 August 2012 — Bed Reserve Coverage '
                            'Changes Resulting from the SMART Act',
                            'https://hfs.illinois.gov/medicalproviders/notices/notice.prn120830b.html'),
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
    "medicare_incontinence": ('Medicare.gov \u2014 Incontinence supplies & adult diapers',
                              'https://www.medicare.gov/coverage/incontinence-supplies-adult-diapers'),
    "medicare_prosthetics": ('Medicare.gov \u2014 Prosthetic devices',
                             'https://www.medicare.gov/coverage/prosthetic-devices'),
    "medicare_supplies": ('Medicare.gov \u2014 Supplies',
                          'https://www.medicare.gov/coverage/supplies'),
    "hfs_591": ('Illinois HFS \u2014 Healthcare and Family Services Medical Programs (HFS 591)',
                'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs591.html'),
    "hfs_m200": ('Illinois HFS \u2014 Handbook for Providers of Medical Equipment and Supplies, '
                 'Chapter M-200 (PDF)',
                 'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/medicalproviders/handbooks/m200.pdf'),
    "idoa_medicaid_limits_2026": ('Illinois Department on Aging \u2014 2026 Illinois Medicaid '
                                  'Income Standards & Resource Limits (PDF)',
                                  'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/ship/'
                                  'documents/medicaidincomeassetlimits.pdf'),
    "hfs_resources_rule": ('Illinois HFS \u2014 89 Ill. Adm. Code 120.380, Resources, emergency amendment effective July 1, 2012 through June 30, 2013 (PDF)',
                           'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/'
                           'sitecollectiondocuments/emergencyrules120_380.pdf'),
    "hfs_exempt_resources_rule": ('Illinois HFS \u2014 89 Ill. Adm. Code 120.381, Exempt Resources, emergency amendment effective July 1, 2012 through June 30, 2013 (PDF)',
                                  'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/'
                                  'sitecollectiondocuments/emergencyrules120_381.pdf'),
    "hfs_ltc_factors_rule": ('Illinois HFS \u2014 89 Ill. Adm. Code 120.385, Factors Affecting '
                             'Eligibility for Long Term Care Services, emergency amendment effective July 1, 2012 through June 30, 2013 (PDF)',
                             'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/'
                             'sitecollectiondocuments/emergencyrules120_385.pdf'),
    # Calling Medicare for a parent, 2026-12-03 (ESCG worker ACQ-538). Read 3 December 2026.
    "cms_10106": ('CMS \u2014 Form CMS-10106, Authorization to Disclose Personal Health Information (03/2026)',
                  'https://www.cms.gov/medicare/cms-forms/cms-forms/downloads/cms10106.pdf'),
    "medicare_11441": ('Medicare.gov \u2014 Talking with a Friend\u2019s or Family Member\u2019s Doctor During an Appointment (CMS Product No. 11441, 04/2025)',
                       'https://www.medicare.gov/publications/11441-talking-with-a-friends-or-family-members-doctor-during-an-appointment.pdf'),
    "medicare_talk": ('Medicare.gov \u2014 Talk to someone',
                      'https://www.medicare.gov/talk-to-someone'),
    "idoa_icc": ('Illinois Department on Aging — Illinois Care Connections (ICC) Referrals',
                 'https://ilaging.illinois.gov/forprofessionals/referrals-to-il-care-connections.html'),
    "medicare_depression": ('Medicare.gov — Depression screening',
                            'https://www.medicare.gov/coverage/depression-screening'),
    # Parent losing their sight, 2026-12-04 (ESCG worker ACQ-610). Read 4 December 2026.
    "medicare_eye_diabetes": ('Medicare.gov \u2014 Eye exams (for diabetes)',
                              'https://www.medicare.gov/coverage/eye-exams-for-diabetes'),
    "medicare_glaucoma": ('Medicare.gov \u2014 Glaucoma screenings',
                          'https://www.medicare.gov/coverage/glaucoma-screenings'),
    "medicare_amd": ('Medicare.gov \u2014 Macular degeneration tests & treatment',
                     'https://www.medicare.gov/coverage/macular-degeneration-tests-treatment'),
    "medicare_eye_routine": ('Medicare.gov \u2014 Eye exams (routine)',
                             'https://www.medicare.gov/coverage/eye-exams-routine'),
    "medicare_eyeglasses": ('Medicare.gov \u2014 Eyeglasses & contact lenses',
                            'https://www.medicare.gov/coverage/eyeglasses-contact-lenses'),
    "medicare_cataract": ('Medicare.gov \u2014 Cataract surgery',
                          'https://www.medicare.gov/coverage/cataract-surgery'),
    "va_vision_care": ('VA.gov \u2014 VA vision care',
                       'https://www.va.gov/health-care/about-va-health-benefits/vision-care/'),
    "va_low_vision": ('VA.gov \u2014 VA blind and low-vision rehabilitation services',
                      'https://www.va.gov/health-care/about-va-health-benefits/vision-care/blind-low-vision-rehab-services/'),
    "va_hines_brc": ('VA.gov \u2014 Hines VA Blind Rehabilitation Center',
                     'https://www.va.gov/hines-health-care/programs/hines-va-blind-rehabilitation-center/'),
    "medicare_health_plans": ('Medicare.gov \u2014 What Medicare health plans cover',
                             'https://www.medicare.gov/what-medicare-covers/what-medicare-health-plans-cover'),
    "il_oib": ('Illinois GATA (CSFA 444-30-0189) \u2014 DHS/DRS Independent Living Services for Older Individuals Who are Blind',
               'https://omb.illinois.gov/public/gata/csfa/Program.aspx?csfa=189'),
    "medicare_hearing_aids": ('Medicare.gov \u2014 Hearing aids',
                              'https://www.medicare.gov/coverage/hearing-aids'),
    "medicare_hearing_exams": ('Medicare.gov \u2014 Hearing & balance exams',
                               'https://www.medicare.gov/coverage/hearing-balance-exams'),
    "idhhc_hearing_aids": ('Illinois Deaf and Hard of Hearing Commission \u2014 Hearing Aids Resources & Assistance Information',
                           'https://idhhc.illinois.gov/resources/hearing-aids-resources.html'),
    "hfs_audiology_handbook": ('Illinois HFS \u2014 Handbook for Providers of Audiology Services (issued January 11, 2019)',
                               'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/e200.pdf'),
    "va_audiology": ('VA Rehabilitation and Prosthetic Services \u2014 VHA Audiology Services',
                     'https://www.rehab.va.gov/audiology/'),
    "va_psas_hearing_aids": ('VA Prosthetic & Sensory Aids Service \u2014 Hearing Aids',
                             'https://www.prosthetics.va.gov/psas/hearing_aids.asp'),
    "medicare_dental": ('Medicare.gov \u2014 Dental services',
                        'https://www.medicare.gov/coverage/dental-services'),
    "hfs_dental": ('Illinois HFS \u2014 Dental Program',
                   'https://hfs.illinois.gov/medicalclients/dental.html'),
    "hfs_adult_dental": ('Illinois HFS \u2014 Adult Dental',
                         'https://hfs.illinois.gov/medicalclients/dental/adultdental.html'),
    "hfs_dental_chart": ('Illinois HFS \u2014 Covered Services Comparison for Children and Adults (dental)',
                         'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/covereddentalservices.pdf'),
    "hfs_dental_faqs": ('Illinois HFS \u2014 Dental Frequently Asked Questions',
                        'https://hfs.illinois.gov/medicalclients/dental/faqs.html'),
    "va_dental": ('VA.gov \u2014 VA dental care',
                  'https://www.va.gov/health-care/about-va-health-benefits/dental-care/'),
    "cms_dme_ncd": ('CMS — National Coverage Determination: Durable Medical '
                    'Equipment Reference List (NCD 280.1)',
                    'https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?'
                    'ncdid=190&ncdver=2&keyword=DME&keywordType=all&areaId=all&'
                    'docType=NCD&contractOption=all&sortBy=relevance&bc=1'),
    "mln_not_covered": ('Medicare Learning Network (CMS) — Items & Services Not '
                        'Covered Under Medicare (MLN906765, September 2025)',
                        'https://www.cms.gov/files/document/mln906765-items-services-not-covered-under-medicare.pdf'),
    "cms_ssbci_2019": ('CMS — Implementing Supplemental Benefits for Chronically '
                       'Ill Enrollees (memo, 24 April 2019)',
                       'https://www.cms.gov/medicare/health-plans/healthplansgeninfo/'
                       'downloads/supplemental_benefits_chronically_ill_hpms_042419.pdf'),
    "cms_ma_cy2025_fs": ('CMS — Contract Year 2025 Medicare Advantage and Part D '
                         'Final Rule (fact sheet)',
                         'https://www.cms.gov/newsroom/fact-sheets/contract-year-2025-medicare-advantage-part-d-final-rule-cms-4205-f'),
    "va_hisa_directive": ('VA — VHA Directive 1173.14(2): Home Improvements and '
                          'Structural Alterations (HISA) Program (26 December 2017, '
                          'amended 16 November 2025)',
                          'https://www.va.gov/vhapublications/ViewPublication.asp?pub_ID=5739'),
    "va_hisa_fayetteville": ('VA Fayetteville Coastal Health Care — Home '
                             'Improvements/Structural Alterations (HISA)',
                             'https://www.va.gov/fayetteville-coastal-health-care/programs/home-improvementsstructural-alterations-hisa/'),
    "va_form_10_0103": ('VA — About VA Form 10-0103 (Application for Assistance in '
                        'Acquiring Home Improvements and Structural Alterations)',
                        'https://www.va.gov/find-forms/about-form-10-0103/'),
    "idoa_fraud_scams": ('Illinois Department on Aging — Reporting Fraud & Scams',
                         'https://ilaging.illinois.gov/protectionadvocacy/fraud.html'),
    "idoa_aps_reporting": ('Illinois Department on Aging — Reporting Abuse (Adult Protective Services)',
                           'https://ilaging.illinois.gov/protectionadvocacy/abuse-reporting.html'),
    "idoa_aps_what_is": ('Illinois Department on Aging — What is Abuse, Neglect or Financial Exploitation',
                         'https://ilaging.illinois.gov/protectionadvocacy/what-is-abuse-neglect-or-financial-exploitation.html'),
    "medicare_report_fraud": ('Medicare.gov — Reporting Medicare fraud & abuse',
                              'https://www.medicare.gov/basics/reporting-medicare-fraud-and-abuse'),
    # Palliative care vs. hospice under Medicare, 2026-12-07 (ESCG worker, DEMAND.md Open item). Read 7 December 2026.
    "cms_palliative_synthesis": ('CMS Innovation Center — Palliative Care: Synthesizing Evidence and Experience, 2012–2021',
                                 'https://www.cms.gov/priorities/innovation/data-and-reports/2022/palliative-care-synthesis-2012-2021'),
    "va_palliative": ('VA.gov — Palliative Care',
                      'https://www.va.gov/geriatrics/pages/Palliative_Care.asp'),
    # Who to call in Illinois, 2026-12-07 (ESCG worker ACQ-734). Read 7 December 2026.
    "idoa_crc2": ('Illinois Department on Aging — Family and Caregiver Resource Centers (Regions 7 to 13, including suburban Cook)',
                  'https://ilaging.illinois.gov/programs/caregiver/crc2.html'),
    "idph_nursing_homes": ('Illinois Department of Public Health — Nursing Homes',
                           'https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes.html'),
    # Illinois Medicaid redetermination/renewal, 2026-12-09 (DEMAND.md Open item,
    # ESCG worker). Read 9 December 2026.
    "hfs_renewingmymedicaid": ('Illinois HFS — Understanding the Renewal Process (Renewing my Medicaid)',
                              'https://hfs.illinois.gov/healthchoice/renewingmymedicaid.html'),
    "hfs_staying_system": ('Illinois HFS — Illinois Medicaid Customer Guide: Staying In The System',
                          'https://hfs.illinois.gov/medicalclients/medicaidguide/stayinginthesystem.html'),
    "hfs_ltc_renewal_notice": ('Illinois HFS Provider Notice, 4 April 2023 — Resuming Medicaid '
                              'Renewals (Long Term Care providers)',
                              'https://hfs.illinois.gov/medicalproviders/notices/notice.prn230404a.html'),
    "hfs_guide_faqs": ('Illinois HFS — Illinois Medicaid Customer Guide: Frequently Asked Questions',
                       'https://hfs.illinois.gov/medicalclients/medicaidguide/medicaidguidefaqs.html'),
    "hfs_hr1_notices": ('Illinois HFS — Illinois Medicaid Customer Guide: HR 1 Customer Notices',
                        'https://hfs.illinois.gov/medicalclients/medicaidguide/hr1customernotices.html'),
    # 2023 reinstatement notice, cited for the 90-day window it described (review
    # packet ops/reviews/illinois-medicaid-redetermination-renewal.md, 9 Dec 2026).
    "hfs_reinstatement_2023": ('Illinois HFS Provider Notice, 21 August 2023 — Medicaid Redetermination: Extended 30-Day Grace Period',
                               'https://hfs.illinois.gov/medicalproviders/notices/notice.prn230821a.html'),
    "hfs_manage_case": ('Illinois HFS — Illinois Medicaid Customer Guide: Manage My Case',
                        'https://hfs.illinois.gov/medicalclients/medicaidguide/manage.html'),
    # Language help for a parent who speaks little English, read 2026-12-12
    # (ESCG worker, strategy lab, lens markets).
    "report_card_laws": ('Illinois Health Care Report Card — Health care legislation (Language Assistance Services Act summary)',
                         'https://healthcarereportcard.illinois.gov/legislation'),
    "medicare_other_languages": ('Medicare.gov — Get Medicare information in other languages',
                                 'https://www.medicare.gov/about-us/other-languages'),
    "medicare_your_rights": ('Medicare.gov — Your Medicare rights',
                             'https://www.medicare.gov/basics/your-medicare-rights/your-rights'),
    "idoa_language_access": ('Illinois Department on Aging — Language Accessibility',
                             'https://ilaging.illinois.gov/language-accessibility.html'),
}


def srcs(*keys):
    return [SRC[k] for k in keys]


# --------------------------------------------------------------------------
# THE GUIDES
# --------------------------------------------------------------------------
GUIDES = [
    {
        "slug": "assisted-living-cost-illinois",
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
        "sources": srcs("carescout", "hfs_slf"),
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
            ("What this means in Evanston", [
                "<p>A statewide median cannot tell you what any one Evanston community "
                "charges, and the spread between communities is wider than a single "
                "number suggests. Rather than guess at a local average, get the actual "
                "numbers from the actual buildings — there are not many of them, and they "
                "will quote you.</p>",
                "<p>The practical move is to collect three written quotes that each "
                "itemise base rent, the current care tier, the community fee and the "
                "second-person fee. Comparing all-in monthly totals is the only "
                "comparison that means anything.</p>",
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
        "bridge": ("Knowing what Medicare covers is a different question from knowing "
               "what kind of care your parent actually needs. Coverage follows the "
               "care; it does not decide it."),
        "title": "Does Medicare Pay for Assisted Living or Nursing Home Care?",
        "h1": "Does Medicare pay for assisted living or nursing home care?",
        "desc": ("Medicare does not pay for assisted living. It pays for a qualifying "
                 "skilled nursing stay — " + F["snf_coins"] + " a day for days 21 to 100 "
                 "in 2026. Here is exactly what is and is not covered."),
        "intent": "coverage question",
        "answer": ("<strong>Medicare does not pay for assisted living</strong>, and it "
                   "does not pay for <strong>long-term custodial</strong> nursing home "
                   "care. It pays only for short-term "
                   "<em>skilled</em> nursing care after a qualifying hospital stay: days "
                   "1&ndash;20 cost <strong>$0</strong>, days 21&ndash;100 cost "
                   "<strong>" + F["snf_coins"] + " each day</strong> in 2026, and from "
                   "day 101 you pay everything."),
        "sources": srcs("mcosts", "msnf", "jimmo"),
        "body": [
            ("The distinction that decides everything", [
                "<p>Medicare divides care into <em>skilled</em> and <em>custodial</em>, "
                "and that single distinction decides whether it pays anything at all.</p>",
                "<p><strong>Skilled care</strong> is nursing or therapy that, in "
                "Medicare's own words, can only be safely and effectively performed by "
                "or under the supervision of licensed professionals — intravenous "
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
                "<p>Two exceptions exist. A doctor in an Accountable Care Organization "
                "with a Skilled Nursing Facility 3-Day Rule Waiver may not need the three "
                "days, and Medicare Advantage plans may waive it too. Ask the hospital "
                "and ask the plan — neither will volunteer it.</p>",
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
            ("Coverage can end early — but not for the reason you will be told", [
                "<p>Coverage can stop before day 100. Families are often told it is "
                "ending because their parent <em>has stopped improving</em>. "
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
        ],
    },

    {
        "slug": "illinois-supportive-living-program",
        "bridge": ("Supportive Living is one setting among several, and it only helps "
               "if it is the setting your parent needs. The programme cannot tell "
               "you whether it is."),
        "title": "Illinois Supportive Living Program Explained",
        "h1": "Illinois Supportive Living Program, explained",
        "desc": ("Illinois Medicaid pays for care in approved Supportive Living "
                 "facilities. It covers services, not room and board. Expect two "
                 "charges, and a " + F["pna"] + " monthly personal needs allowance."),
        "intent": "Illinois Medicaid programme",
        "answer": ("The Supportive Living Program is how Illinois Medicaid pays for "
                   "assisted-living-style care. It covers the <strong>cost of "
                   "services</strong> in an approved Supportive Living facility. The "
                   "resident pays a state-set room and board charge, plus a "
                   "<strong>group care credit</strong> calculated from their own income, "
                   "and keeps a personal needs allowance of <strong>" + F["pna"] +
                   " a month</strong>."),
        "sources": srcs("hfs_slf", "hfs_rb", "hfs_hcbs", "hfs_slp_rates"),
        "body": [
            ("What it is, and what it is not", [
                "<p>A Supportive Living facility is not the same thing as a private-pay "
                "assisted living community, and it is not a nursing home. It is a "
                "separate category of setting, approved by the state, where Medicaid pays "
                "for the care a resident receives.</p>",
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
                "the rest.</p>",
                "<p>So there is no sum on this page that produces your parent's figure, "
                "and any site that offers you one is guessing. The amount owed is "
                "determined by the state for that individual, from documents you have "
                "not filed yet. What you can know in advance is the method, the two "
                "charges, and the one thing that is fixed: the <strong>" + F["pna"] +
                " personal needs allowance</strong> a resident keeps for everything "
                "personal — clothing, haircuts, a phone, gifts for grandchildren. Most "
                "residents owe both charges; a resident avoids the group care credit "
                "only when their income equals the SSI amount.</p>",
            ]),
            ("Questions worth asking before you apply", [
                "<ul class=\"res__list\">"
                "<li>Is this specific community an approved Supportive Living facility?</li>"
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
        "bridge": ("An inspection record tells you how well a community does its job. "
               "It cannot tell you whether that is the job your parent needs doing "
               "in the first place."),
        "title": "How to Check Illinois Nursing Home Inspection Records",
        "h1": "How to check an Illinois care community's inspection record",
        "desc": ("Illinois publishes inspection and complaint records for licensed "
                 "facilities, and Medicare publishes staffing and quality data. Here is "
                 "how to look up any community before you visit."),
        "intent": "how-to / due diligence",
        "answer": ("Two free public tools. The <strong>Illinois Department of Public "
                   "Health Health Care Report Card</strong> publishes inspection and "
                   "complaint information for licensed Illinois facilities. "
                   "<strong>Medicare Care Compare</strong> publishes staffing levels, "
                   "inspection findings and quality measures for Medicare-certified "
                   "nursing homes. Check both before you tour anywhere."),
        "sources": srcs("idph", "mcompare"),
        "body": [
            ("Start with the state", [
                "<p>The Illinois Department of Public Health licenses and inspects "
                "long-term care facilities in this state and publishes what it finds. "
                "Search the Health Care Report Card by facility name or location.</p>",
                "<p>What you are looking for is not a perfect record — almost nobody has "
                "one. You are looking for <em>patterns</em>. A single citation three "
                "years ago that was corrected is noise. The same category of problem "
                "appearing in consecutive inspections is a signal.</p>",
            ]),
            ("Then check Medicare Care Compare", [
                "<p>Medicare Care Compare covers Medicare-certified nursing homes and "
                "publishes something the state tool does not emphasise: reported staffing "
                "levels, including registered nurse hours per resident per day, and "
                "staff turnover.</p>",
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
                "<p>Note the scope limit honestly: Care Compare covers nursing homes. "
                "Assisted living is licensed by the state rather than Medicare-certified, "
                "so for assisted living the Illinois tool is the one that applies.</p>",
            ]),
            ("Reading a record without panicking", [
                "<ul class=\"res__list\">"
                "<li><strong>Check the date.</strong> A finding from four years ago under "
                "different management is weaker evidence than one from last quarter.</li>"
                "<li><strong>Check severity.</strong> Citations are scaled. A paperwork "
                "deficiency is not a resident-harm finding.</li>"
                "<li><strong>Check whether it recurred.</strong> Correction is normal. "
                "Repetition is the problem.</li>"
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
        "title": "Assisted Living vs. Memory Care vs. Skilled Nursing vs. Rehabilitation",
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
        "desc": ("Illinois pays for homemaker help, adult day service and emergency "
                 "response for some older adults who would otherwise need a nursing "
                 "home. Here is who qualifies and how to start."),
        "intent": "staying at home",
        "answer": ("Possibly. Illinois runs the <strong>Community Care Program</strong>, "
                   "which the Department on Aging describes as helping older adults "
                   "&ldquo;who might otherwise need nursing home care to remain in their "
                   "homes.&rdquo; It is for people <strong>60 or older</strong> with "
                   "<strong>non-exempt assets of " + F["ccp_assets"] + " or less</strong> "
                   "and an assessed need for long-term care. A house, a car and personal "
                   "furnishings are exempt from that asset figure. You start by calling "
                   "the Senior HelpLine on <strong>" + F["ccp_line"] + "</strong>."),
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
                "<p>Call the <strong>Senior HelpLine</strong> on <strong>"
                + F["ccp_line"] + "</strong>. HFS instructs callers to choose a language "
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
        # Researched and verified in the cloud routine's own run on this date,
        # not on the library's original 2026-10-18 review date.
        "reviewed": "2026-10-23",
        "title": "How Illinois Medicaid Pays for Long-Term Care (and What Spend-Down Means)",
        "h1": "How Illinois Medicaid pays for long-term care, and what spend-down means",
        "desc": ("Illinois Medicaid can pay for nursing home and other long-term care. "
                 "Here is what it actually covers, how to apply, and what a "
                 "&ldquo;spend-down&rdquo; is for a family whose income or assets are "
                 "too high to qualify outright."),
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
                        "hfs_spousal2026", "hfs_elderly"),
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
                "<p>This is the detail families miss: nursing home care is expensive "
                "enough that the monthly spend-down amount for someone in a facility is "
                "often met immediately by the facility's own bill. Spenddown is "
                "frequently the route by which a long nursing home stay ends up "
                "Medicaid-covered even when the same person would not have qualified for "
                "Medicaid the month before they were admitted.</p>",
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
                "the DHS caseworker handling the case.</p>",
            ]),
            ("A figure this guide will not publish", [
                "<p>Illinois law sets a monthly personal needs allowance for Medicaid "
                "nursing facility residents &mdash; a small amount of their own income "
                "protected for personal spending rather than put toward the cost of "
                "care. This guide went looking for the current figure on the HFS public "
                "notice that sets it, and could not read a verifiable number off that "
                "document. Rather than repeat a figure picked up secondhand, this guide "
                "leaves it out. Ask the nursing facility's business office or the DHS "
                "caseworker what the current personal needs allowance is before "
                "assuming any number you have seen elsewhere.</p>",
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
        "bridge": ("Some concerns are a problem with the care being given. Others are a "
               "sign the setting itself no longer matches what your parent needs. "
               "Those two look alike from the outside."),
        "reviewed": "2026-10-23",
        "title": "How to Report a Problem at an Illinois Nursing Home or Assisted Living Facility",
        "h1": "How to report a problem at an Illinois care facility",
        "desc": ("Illinois runs two separate channels for a concern about a nursing home "
                 "or assisted living community: a resident advocate who works the problem "
                 "with you, and a state regulator who investigates it. Here is which to "
                 "call, and when."),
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
        "sources": srcs("idoa_ombudsman", "idoa_ombudsman_contact", "idph_ccr"),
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
                "<p>The same page states that for a long-term care complaint "
                "specifically, that same number reaches the department's Bureau of "
                "Long-Term Care. Besides the phone line, the page lists three other ways "
                "to file: online through the OHCR Portal, by fax at 217-524-8885, or by "
                "e-mail to DPH.CCR@illinois.gov using the Health Care Facilities "
                "Complaint Form. Written complaints can also go by mail to the Illinois "
                "Department of Public Health, Office of Health Care Regulation, Central "
                "Complaint Registry, 525 W. Jefferson St., Ground Floor, Springfield, IL "
                "62761-0001.</p>",
                "<p>IDPH says your identity is not disclosed to the facility, and you "
                "may file anonymously or leave contact information to receive written "
                "notice of the outcome. Describing who, what, when, where and how gives "
                "investigators the most to work with.</p>",
            ]),
            ("A number this guide will not publish", [
                "<p>The Ombudsman Program's own page carries a separate navigation link "
                "reading &ldquo;Report Abuse: 1-866-800-1409,&rdquo; but the page itself "
                "never states what that line reaches or how it relates to the HelpLine "
                "number above it. Rather than guess at an unexplained number on a "
                "government page, this guide leaves it out. If you come across it "
                "elsewhere, confirm what it connects to with the Department on Aging "
                "before relying on it.</p>",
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
        "bridge": ("Estate recovery is a question about money after the fact. It sits "
               "downstream of a more immediate one: what level of care your parent "
               "needs now."),
        "reviewed": "2026-10-24",
        "title": "Will Illinois Take My Parent's House After Medicaid Pays for Care?",
        "h1": "Will Illinois take my parent&rsquo;s house after Medicaid pays for care?",
        "desc": ("Illinois can file a claim against a Medicaid recipient's estate after "
                 "they die, but only against the estate &mdash; never against heirs "
                 "personally &mdash; and the first $25,000 of every estate is protected "
                 "by law. Here is what the state can and cannot reach."),
        "intent": "worry / paying for care",
        "answer": ("Not automatically, and never from your own pocket. Illinois HFS can "
                   "file a claim against a Medicaid recipient's <strong>estate</strong> "
                   "after death to recover what it paid for long-term care &mdash; "
                   "but it &ldquo;will never ask for more money than it paid for "
                   "services,&rdquo; it cannot touch the "
                   "<strong>first $25,000</strong> of any estate with a death on or "
                   "after 1 July 2022, and it does not pursue a claim at all while a "
                   "spouse, a child under 21, or a disabled child survives. Heirs are "
                   "never required to pay a claim from their own money."),
        "sources": srcs("hfs_estate_guide", "hfs_estate_faq", "hfs_estate_liens"),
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
                "assistance received, and medical-assistance-only recipients in a "
                "long-term care facility can face a lien, equal to all medical "
                "assistance paid before and during the stay, but only after "
                "<strong>120 consecutive days</strong> in the facility. No lien is filed "
                "if the home is occupied by a spouse, a child under 21, a disabled "
                "child of any age, or in some cases a sibling, and a lien is released if "
                "the resident is discharged home.</p>",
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
            ("The hardship waiver, and a deadline this guide could not verify", [
                "<p>Heirs can ask HFS to waive a claim on grounds of undue hardship. Its "
                "guide gives examples of what that can look like: the property was a "
                "family business, farm or ranch that provided the heirs' main income for "
                "at least 12 months before death; paying the claim would mean the heirs "
                "need government financial help they do not currently need; or paying it "
                "would cause them to lose government help they currently receive. The "
                "application is available on the HFS site in six languages, and the "
                "heir must request the waiver and supply the proof HFS asks for.</p>",
                "<p><strong>This guide went looking for how long heirs have to request "
                "that waiver after being notified, and could not find a deadline stated "
                "on either HFS page it read.</strong> Secondary sources online quote a "
                "60-day window, but that figure was not read off a primary HFS page, so "
                "it does not appear here. If a hardship waiver matters to your family, "
                "ask HFS directly &mdash; the Department of Human Services Helpline is "
                "<strong>1-800-843-6154</strong> (TTY 1-866-324-5553), Monday to Friday "
                "&mdash; or ask an elder law attorney, rather than relying on a deadline "
                "repeated secondhand.</p>",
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
        "reviewed": "2026-10-25",
        "title": "Does Medicare Pay for Hospice Care at Home?",
        "h1": "Does Medicare pay for hospice care at home?",
        "desc": ("Medicare pays " + F["hospice_zero"] + " for covered hospice care once a "
                 "doctor certifies six months or less to live and your parent chooses "
                 "comfort care over a cure. Here is exactly what that does and does not "
                 "include."),
        "intent": "coverage question",
        "answer": ("<strong>Yes, for the hospice benefit itself.</strong> Medicare pays "
                   "<strong>" + F["hospice_zero"] + "</strong> for covered hospice care "
                   "once a hospice doctor and your parent&rsquo;s own doctor (if they have "
                   "one) certify a life expectancy of six months or less, and your parent "
                   "chooses comfort care instead of treatment to cure the illness. You may "
                   "still pay <strong>up to " + F["hospice_rx_copay"] + "</strong> per "
                   "prescription for pain and symptom drugs, and <strong>" +
                   F["hospice_respite_coins"] + "</strong> coinsurance for a short inpatient "
                   "respite stay. What it does not pay is room and board if your parent "
                   "lives in a facility, or anything meant to cure the terminal illness."),
        "sources": srcs("mhospice", "mcosts"),
        "body": [
            ("What the hospice benefit actually pays for", [
                "<p>Medicare describes hospice as &ldquo;end-of-life care for people with "
                "illnesses that can&rsquo;t be cured,&rdquo; delivered under Part A. It is "
                "not a different, better version of regular treatment &mdash; it is a "
                "different goal. Once your parent elects hospice, the aim shifts from "
                "curing the terminal illness to managing pain and symptoms and being "
                "comfortable.</p>",
                "<p>For <strong>covered</strong> hospice care from a Medicare-approved "
                "hospice provider, Medicare pays <strong>" + F["hospice_zero"] +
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
                "still alive after six months, hospice continues as long as a hospice "
                "doctor or nurse practitioner recertifies eligibility after a face-to-face "
                "visit. People do come off hospice &mdash; because they improve, or "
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
                "hospice benefit at all</li></ul>",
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
        "reviewed": "2026-10-26",
        "title": "Independent Living in Evanston and the North Shore, Explained",
        "h1": "Independent living in Evanston and the North Shore, explained",
        "desc": ("Independent living is housing with services, not care. What is in "
                 "the monthly fee, how it differs from licensed assisted living, and "
                 "why no Illinois median figure appears on this page."),
        "intent": "lifestyle question",
        "answer": ("<strong>Independent living is housing with services, not "
                   "care.</strong> A private apartment, cottage or townhouse, with "
                   "some combination of meals, housekeeping, grounds and transport "
                   "folded into one monthly fee. Generally <strong>no hands-on help "
                   "with bathing or dressing, and generally no nursing staff on the "
                   "floor</strong>. Nobody has to need anything to move in, which is "
                   "the point: most people who do it are well, and they do it while "
                   "they still get to choose."),
        "sources": srcs("idph_al_div", "mcosts", "carescout"),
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
                "regulations were adopted in December 2001. IDPH publishes the list "
                "of licensed establishments.</p>",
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
                "insurance; independent living is housing. The same is true of "
                "assisted living, which is the misunderstanding most families "
                "arrive with.</p>"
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
                '<span class="fork__h">I&rsquo;d like to explore a tour</span>'
                '<span class="fork__p">Skip the questions entirely. This one '
                'asks for your name and one way to reach you, and sends '
                'nothing until you tick the box. It reaches the person who '
                'runs this guide, who reads every one himself.</span></a>'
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
                "decision. Nothing obliges anyone to move.</p>"
            ]),
            ("Where this fits with the rest of this site", [
                "<p>If the question is whether someone needs help rather than wants "
                "less house, start with "
                "<a href=\"/guides/levels-of-senior-care-explained/\">the levels of "
                "care explained</a>. If the question is cost, "
                "<a href=\"/guides/assisted-living-cost-illinois/\">what assisted "
                "living actually costs in Illinois</a> carries the figures this page "
                "deliberately does not. For a wartime veteran or a surviving spouse, "
                "<a href=\"/guides/va-aid-and-attendance-benefit/\">VA Aid and "
                "Attendance</a> is a cash benefit that can go toward any setting, "
                "including this one.</p>",
                "<p>This guide did not research entrance-fee refund law, Life Plan or "
                "continuing-care contract regulation in Illinois, or how an entrance "
                "fee interacts with Medicaid eligibility later. Those are real "
                "questions and they are not answered here &mdash; ask a lawyer who "
                "practises elder law in Illinois before signing anything carrying an "
                "entrance fee.</p>"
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
        "desc": ("The most a wartime veteran with no dependents can receive with Aid "
                 "and Attendance is " + F["va_mapr_aa_single"] + " a year &mdash; the "
                 "whole pension at that rate, not an extra payment, and a ceiling reduced "
                 "by the veteran&rsquo;s own income. Here is who actually qualifies, and "
                 "how a surviving spouse&rsquo;s own pension differs."),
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
        "reviewed": "2026-10-27",
        "title": "Can a Veteran Get Paid In-Home Care Through the VA?",
        "h1": "Can a veteran get paid in-home care through the VA?",
        "desc": ("VA.gov describes a consumer-directed benefit called Veteran "
                 "Directed Care that lets an eligible veteran set a spending plan "
                 "and hire their own help at home, including a family member. "
                 "Here is who qualifies and how to start, in VA.gov&rsquo;s own "
                 "words."),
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
                "needing a service VA does not provide at any facility or living "
                "somewhere without a full-service VA facility nearby.</p>",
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
                "the future, and then: &ldquo;If Veteran Directed Care seems "
                "right for you, talk with your VA social worker and find out if "
                "it is available&rdquo; in your location.</p>",
                "<p>A veteran who is not yet enrolled in VA health care has to "
                "clear that step first, since enrollment is one of the stated "
                "gates above. VA.gov lists four ways to apply for VA health "
                "care: online, by phone at <strong>877-222-8387</strong> "
                "(Monday&ndash;Friday, 8:00 a.m. to 8:00 p.m. ET), by mailing a "
                "signed VA Form 10-10EZ to the Health Eligibility Center, PO Box "
                "5207, Janesville, WI 53547-5207, or in person at the nearest VA "
                "medical centre or clinic with the same signed form in hand.</p>",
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
        "reviewed": "2026-10-29",
        "title": "Is There Help for the Caregiver, Not Just the Parent, in Illinois?",
        "h1": "Is there help for the caregiver, not just the parent, in Illinois?",
        "desc": ("Illinois runs a Family Caregiver Support Program built around "
                 "the person doing the caring, not the person being cared for "
                 "&mdash; respite, counselling, training and a local resource "
                 "centre. Here is what the Department on Aging&rsquo;s own pages "
                 "say it covers, and what they do not say."),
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
                "at all. The Department&rsquo;s own answer to &ldquo;Where can "
                "I find out about services nearest to me?&rdquo; is to "
                "&ldquo;inquire at your local Caregiver Resource Center or "
                "your local Area Agency on Aging,&rdquo; or to call the "
                "Senior HelpLine.</p>",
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
                "<p>If your parent lives outside Illinois, the Department's "
                "own guidance is to contact the Caregiver Resource Center "
                "nearest to <em>your parent</em>, not to you &mdash; the "
                "service follows the older adult's location.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This programme supports the person doing the caring. It "
                "is not the same thing as Illinois paying for help at home "
                "for the older adult, which is a separate Medicaid-funded "
                'programme covered in <a '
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
        "title": "Who Can Help My Parent Choose a Medicare Plan for Free in Illinois?",
        "h1": "Who can help my parent choose a Medicare plan for free in Illinois?",
        "desc": ("Illinois runs a free, unbiased Medicare counselling service "
                 "called SHIP. What the Department on Aging's own pages say "
                 "it actually does, what it does not say, and how to reach a "
                 "counsellor directly."),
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
        "slug": "illinois-medicare-savings-program",
        "bridge": ("Qualifying for help with a Medicare premium says nothing "
               "about what kind of care your parent actually needs, or "
               "whether assisted living is even the right next step."),
        "reviewed": "2026-10-30",
        "title": "Illinois Medicare Savings Programs: QMB, SLMB and QI Explained",
        "h1": "Can Illinois help pay my parent's Medicare premium? QMB, SLMB and QI, explained",
        "desc": ("Illinois runs three Medicare Savings Programs that use "
                 "Medicaid to pay part or all of a Medicare premium. What "
                 "QMB, SLMB and QI each cover, the state's dated 2026 "
                 "income and asset limits, and how to apply."),
        "intent": "how-to / eligibility",
        "answer": ("<strong>Illinois runs three Medicare Savings Programs &mdash; QMB, "
                   "SLMB and QI &mdash; that use Medicaid to pay part or all of a "
                   "Medicare beneficiary's premium, and QMB also pays Medicare's "
                   "deductibles and coinsurance.</strong> A caseworker decides which "
                   "of the three a person qualifies for, against income and asset "
                   "limits the state republishes every April. Medicare.gov's own "
                   "advice to anyone unsure: &ldquo;Even if you don't think you "
                   "qualify, you should still apply.&rdquo;"),
        "sources": srcs("mmsp", "ilaging_msp_chart", "hfs_qmb"),
        "body": [
            ("Three programmes that pay Medicare costs through Medicaid", [
                "<p>The Illinois Department on Aging's own chart describes the "
                "Medicare Savings Program plainly: it &ldquo;is a State Medicaid "
                "program that can help to pay Medicare premiums, and possibly "
                "deductibles, and coinsurance for Medicare beneficiaries (elderly "
                "or disabled) who qualify.&rdquo; It is not a separate pension or a "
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
                "coinsurance. Medicare.gov adds a practical consequence: once "
                "enrolled in QMB, &ldquo;your provider isn't allowed to bill you&rdquo; "
                "for the services and items Medicare covers, beyond a small Medicaid "
                "copayment in some cases.</p>",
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
                "April&rdquo;; Illinois automatically disregards $25 of income, so "
                "$25 should be added to a household's income before comparing it "
                "against the limits above; and the asset limits shown do not yet "
                "include an additional $1,500 (single) or $3,000 (couple) burial "
                "allowance deduction a household may also claim.</p>",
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
                "<p>Medicare.gov states that qualifying for QMB, SLMB or QI brings "
                "automatic qualification for <strong>Extra Help</strong>, the "
                "federal programme that caps what a beneficiary pays toward Part D "
                "prescription drug costs. For 2026, Medicare.gov gives that cap as "
                "<strong>no more than $12.65 for each covered drug</strong>. A "
                "household applying for one of the three Medicare Savings Programs "
                "is therefore applying for drug-cost help at the same time, without "
                "a separate form.</p>",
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
        "slug": "illinois-advance-directive-power-of-attorney",
        "bridge": ("Naming who decides your parent&rsquo;s medical care is a "
               "different question from knowing what kind of care they "
               "actually need right now."),
        "reviewed": "2026-10-31",
        "title": "Power of Attorney for Health Care in Illinois, Explained",
        "h1": "Does my parent need a power of attorney for health care in Illinois?",
        "desc": ("Illinois does not require a power of attorney for health care, "
                 "but without one state law still appoints a decision-maker for "
                 "your parent, in a fixed order you do not get to choose. What "
                 "each of Illinois&rsquo;s four advance directives does, and who "
                 "decides if your parent has none."),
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
                "say so themselves (Illinois Living Will Act, 755 ILCS 35/1)</li>"
                "<li><strong>Mental Health Treatment Preference Declaration</strong> "
                "&mdash; records consent to, or refusal of, specific mental health "
                "treatments in advance (Mental Health Treatment Preference "
                "Declaration Act, 755 ILCS 43/10)</li>"
                "<li><strong>Practitioner Orders for Life-Sustaining Treatment "
                "(POLST)</strong> &mdash; a medical order, signed by a doctor as "
                "well as your parent, setting out which life-sustaining "
                "treatments to use or withhold (Health Care Surrogate Act)</li>"
                "</ul>",
                "<p>None of the four is required. The Illinois Department of "
                "Public Health states plainly that no facility, health care "
                "professional or insurer can require your parent to execute any "
                "of them as a condition of receiving treatment or insurance: "
                "&ldquo;It is entirely your decision.&rdquo;</p>",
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
                "<p>Free forms &mdash; a &ldquo;Power of Attorney for Health "
                "Care&rdquo; document and a Spanish-language version &mdash; are "
                "published by both the Illinois Department of Public Health and "
                "the Illinois Department on Aging.</p>",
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
                "<p>That order has real limits built into it, too. A surrogate "
                "who is not a court-appointed guardian <strong>cannot</strong> "
                "direct the withdrawal or withholding of life-sustaining "
                "treatment unless two doctors certify a qualifying condition "
                "&mdash; a terminal condition, permanent unconsciousness, or an "
                "incurable or irreversible condition. The same surrogate also "
                "cannot consent to electroconvulsive treatment, psychotropic "
                "medication, or admission to a mental health facility, without "
                "a court&rsquo;s approval. A Power of Attorney for Health Care "
                "is what lets your parent choose their own decision-maker "
                "instead of relying on this default order, and lets that chosen "
                "agent act without those extra restrictions.</p>",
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
                "<p>Under the federal Patient Self-Determination Act, Medicare "
                "and Medicaid providers &mdash; including nursing facilities "
                "&mdash; must tell your parent about the right to make an "
                "advance directive, in the Illinois Department of Public "
                "Health&rsquo;s words, &ldquo;upon admission to a facility or "
                "when provision of care begins.&rdquo; No facility can condition "
                "treatment on actually signing one.</p>",
                "<p>If a facility objects to following your parent&rsquo;s "
                "directive on moral or religious grounds, the Illinois "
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
        "slug": "illinois-benefit-access-program",
        "bridge": ("A cheaper license plate and free transit rides are a "
               "different question from whether your parent can still get "
               "around safely enough to use either one."),
        "reviewed": "2026-11-01",
        "title": "Illinois Benefit Access Program: Free Transit and a Cheaper License Plate",
        "h1": "Illinois Benefit Access Program: free transit and a cheaper license plate",
        "desc": ("A state programme, formerly called Circuit Breaker, gives "
                 "income-eligible seniors and people with disabilities free "
                 "rides on public transit and a discounted vehicle "
                 "registration &mdash; here is the Illinois Department on "
                 "Aging&rsquo;s own eligibility rule, income limits and how "
                 "to apply."),
        "intent": "benefits assistance",
        "answer": ("<strong>Yes &mdash; the Illinois Department on Aging runs "
                   "the Benefit Access Program</strong>, which gives "
                   "qualifying seniors and people with disabilities two "
                   "things: free rides on local public transit, and a "
                   "discounted license plate sticker through the Secretary "
                   "of State. To qualify, a person must be 65 or older "
                   "before January 1 of the current year (or turning 65 "
                   "this year), live in Illinois, and have had gross "
                   "household income below a published limit for the last "
                   "closed tax year &mdash; <strong>$33,562</strong> for one "
                   "person, <strong>$44,533</strong> for two, or "
                   "<strong>$55,500</strong> for three, as stated on the "
                   "Department&rsquo;s own page. Applications are online "
                   "only, and eligibility can take up to eight weeks to "
                   "determine."),
        "sources": srcs("idoa_benefit_access", "idoa_benefit_access_faq",
                        "idoa_benefit_access_ridefree"),
        "body": [
            ("What the programme actually gives you", [
                "<p>The Illinois Department on Aging describes Benefit "
                "Access as two separate benefits bundled under one "
                "application. The first is a <strong>Ride Free Transit "
                "benefit</strong>: approved seniors and people with "
                "disabilities ride free on local public transit, though the "
                "Department says the rider must still &ldquo;contact your "
                "local public transit system to find out what their "
                "requirements are&rdquo; before the free ride works in "
                "practice. The second is a <strong>license plate "
                "discount</strong>, administered through the Secretary of "
                "State&rsquo;s Office once a certificate of eligibility is "
                "presented there.</p>",
                "<p>This programme was formerly known as the Circuit "
                "Breaker programme; the Department&rsquo;s current pages use "
                "the name Benefit Access Program throughout and describe no "
                "separate cash payment or rebate &mdash; the benefit is the "
                "transit ride and the plate discount themselves, not a "
                "cheque.</p>",
            ]),
            ("Who qualifies", [
                "<p>Age or disability: the Department&rsquo;s main Benefit "
                "Access page says an applicant must be &ldquo;65 years of "
                "age or older before January 1 of the current year&rdquo; "
                "(or turning 65 this year), while the Department&rsquo;s own "
                "FAQ page states it slightly differently, as 65 or older "
                "&ldquo;by December 31 of the current year.&rdquo; Both "
                "pages agree on the alternative path: at least 16 before "
                "January 1 of the current year and determined &ldquo;totally "
                "and permanently disabled&rdquo; before that date. This "
                "guide read both pages and is reporting the discrepancy "
                "rather than picking one &mdash; if your parent&rsquo;s "
                "birthday falls between those two dates, confirm directly "
                "with the Senior HelpLine before assuming either way.</p>",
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
                "1/1/2020,&rdquo; meaning these three thresholds have been "
                "unchanged since 2020 rather than adjusted since. A "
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
                "need to be a U.S. citizen to qualify, but does need a Social "
                "Security number to complete the application &mdash; and, if "
                "married, both spouses need their own.</p>",
            ]),
            ("How to apply, what happens after, and how long it lasts", [
                "<p>The Department is explicit that the <strong>Benefit "
                "Access Application must be filed online</strong> &mdash; "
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
                "<p>The FAQ states eligibility is good for <strong>two "
                "years</strong> from approval, and that an applicant may "
                "reapply beginning 90 days before it expires &mdash; "
                "consistent with the Ride Free page&rsquo;s instruction to "
                "submit a new application &ldquo;every other year.&rdquo;</p>",
                "<p>For help with the application, the Department points "
                "people to a local Senior Health Assistance Program office "
                "or Area Agency on Aging, or the Senior HelpLine at "
                "<strong>" + F["ccp_line"] + "</strong> (711 TRS for deaf and "
                "speech-impaired callers). The Department advises having a "
                "Social Security number ready when calling.</p>",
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
        "slug": "illinois-home-delivered-meals",
        "bridge": ("Knowing your parent can get a meal delivered to the door is a "
               "different question from knowing whether living alone, even "
               "well-fed, is still safe."),
        "reviewed": "2026-11-02",
        "title": "Can My Parent Get Home-Delivered Meals in Illinois?",
        "h1": "Can my parent get home-delivered meals in Illinois?",
        "desc": ("Illinois funds a Senior Nutrition Program that delivers meals "
                 "to older adults who cannot easily cook or shop for themselves "
                 "&mdash; what it actually covers, who it is for, and how to "
                 "reach the agency that runs it where you live."),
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
                   "provider, and the easiest way to be connected to the "
                   "right one is the Senior HelpLine."),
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
                "recommended dietary allowances. Providers also offer "
                "nutrition screening &mdash; a nutritional-risk checklist "
                "available in English and Spanish &mdash; plus nutrition "
                "education, counselling and cooking classes in some areas.</p>",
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
                "receiving meals once contacted. Demand for Older Americans "
                "Act services can outrun funding in a given county in a given "
                "year; this guide will not predict your parent's wait from a "
                "state webpage that does not address it. Ask the local agency "
                "directly when you call.</p>",
            ]),
            ("Finding the agency that covers Evanston", [
                "<p>Illinois delivers this programme through a network of "
                "<strong>Area Agencies on Aging</strong>, each covering a "
                "Planning and Service Area the department has drawn across "
                "the state. The department's own Area Agencies on Aging page "
                "lets you find yours by clicking a map, browsing a list, or "
                "picking your county from a drop-down &mdash; and it lists "
                "Cook County twice, once for the City of Chicago and once "
                "for suburban Cook County, so Evanston families need to pick "
                "the entry that actually matches a north-suburban address, "
                "not the Chicago one.</p>",
                "<p>The department's map-based lookup tool is not something "
                "this guide can read and quote text from, so it will not "
                "name a specific agency, address or direct phone number here "
                "that it did not itself verify on the page. The reliable "
                "route is the same one the department gives on its nutrition "
                "page: call the <strong>Senior HelpLine</strong> at "
                "<strong>1-800-252-8966 (711 TRS)</strong> and ask to be "
                "connected to the nutrition provider or Area Agency on Aging "
                "that covers your parent's address.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This is a different programme from the one most families "
                "find first. "
                '<a href="/guides/illinois-community-care-program/">Can my '
                "parent get paid help at home in Illinois?</a> covers "
                "homemaker help, adult day service and emergency response "
                "through the Community Care Program, which runs on its own "
                "asset and need test. The nutrition programme described here "
                "is funded separately, under the federal Older Americans Act, "
                "and is not means-tested on this page the way the Community "
                "Care Program is.</p>",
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
        "reviewed": "2026-11-03",
        "title": "What to Do About Suspected Elder Abuse or Neglect at Home in Illinois",
        "h1": "What to do about suspected elder abuse or neglect at home in Illinois",
        "desc": ("Illinois runs a statewide Adult Protective Services hotline for "
                 "abuse, neglect, exploitation and self-neglect of an older adult "
                 "living in the community &mdash; a different line from the one "
                 "that covers a nursing home or assisted living facility. Here is "
                 "who it covers, what the state's own pages say happens after you "
                 "call, and the line it does not reach."),
        "intent": "how-to / safety",
        "answer": ("Call the Illinois <strong>Adult Protective Services (APS) "
                   "hotline at 1-866-800-1409</strong>, 24 hours a day (711 for "
                   "Illinois Relay). The Illinois Department on Aging says APS "
                   "&ldquo;investigates reports of abuse, neglect, exploitation, "
                   "and self-neglect of adults age 60 or older, and adults age "
                   "18-59 with disabilities living in the community.&rdquo; That "
                   "last phrase matters: APS is for someone living at home or in "
                   "the community, not in a nursing home or assisted living "
                   "facility &mdash; a suspected problem there goes to the Long-"
                   "Term Care Ombudsman or the Illinois Department of Public "
                   "Health instead."),
        "sources": srcs("idoa_aps_program", "idoa_aps_definitions", "idoa_engage"),
        "body": [
            ("Two different hotlines, and this guide is about one of them", [
                "<p>Illinois splits elder-safety reporting the same way it "
                "splits facility complaints: by where the person lives. If "
                "your parent lives in their own home, an apartment, or with "
                "family &mdash; anywhere outside a licensed care facility "
                "&mdash; the Illinois Department on Aging's <strong>Adult "
                "Protective Services</strong> program is the state channel. "
                "Its own programme page states it &ldquo;investigates reports "
                "of abuse, neglect, exploitation, and self-neglect of adults "
                "age 60 or older, and adults age 18-59 with disabilities "
                "living in the community.&rdquo;</p>",
                "<p>A concern about a nursing home or assisted living "
                "community is a different problem with a different number "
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
                "<p>The same page lists <strong>self-neglect</strong> as its "
                "own allegation type &mdash; a report that an older adult's "
                "own inability to care for themselves, with no one else at "
                "fault, has put them at risk &mdash; but the page this guide "
                "read does not itself spell out a definition for that term. A "
                "family worried that a parent living alone is no longer "
                "managing &mdash; not eating, not taking medication, not "
                "keeping the home safe &mdash; does not need a suspect to "
                "call; self-neglect on its own is a reportable concern.</p>",
            ]),
            ("How to report, and what the state says happens next", [
                "<p>The hotline is <strong>1-866-800-1409</strong>, which the "
                "department's APS Definitions page gives as the number "
                "&ldquo;to report abuse, neglect, or exploitation,&rdquo; "
                "alongside <strong>711</strong> for Illinois Relay for deaf and "
                "speech-impaired callers. The department's Engage page, aimed "
                "at explaining the process to someone thinking about calling, "
                "says a report can be made anonymously and that &ldquo;your "
                "name as the reporter is confidential&rdquo; &mdash; it adds "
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
                "invent a number of hours or days. Nor do the pages this guide "
                "read state who, by law, is required to report &mdash; a "
                "<strong>mandated reporter</strong> page exists and is linked "
                "from the department's site, but this guide did not fetch it, "
                "so it will not describe mandated-reporter rules on the "
                "strength of a link alone. And while the Engage page mentions, "
                "in a single success story, that a case was referred to a "
                "State's Attorney, nothing on the pages read states a general "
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
        "slug": "illinois-nursing-home-resident-rights",
        "bridge": ("Knowing what rights your parent has on paper is a "
               "different question from knowing whether the facility "
               "they are in is still the right level of care for them."),
        "reviewed": "2026-11-04",
        "title": "What Rights Does Your Parent Have in an Illinois Care Facility?",
        "h1": "What rights does your parent have in an Illinois nursing home or care facility?",
        "desc": ("The Illinois Department on Aging publishes a plain-language "
                 "brochure of residents' rights for long-term care facilities "
                 "&mdash; on money, privacy, discharge and grievances. Here is "
                 "what it actually says, read off the document itself."),
        "intent": "informational / advocacy",
        "answer": ("Illinois residents of nursing homes and other long-term "
                   "care facilities keep legal rights that the facility cannot "
                   "override: a say in their own care, privacy, control of "
                   "their own money, a written contract, and protection from "
                   "being discharged except for one of four stated reasons. "
                   "The Illinois Department on Aging sets these out in a "
                   "brochure called <em>Residents&rsquo; Rights for People in "
                   "Long-Term Care Facilities</em>. It is a summary, not the "
                   "full statute &mdash; the brochure itself says to ask your "
                   "ombudsman for the complete list."),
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
                "resident's room, and the facility may not share information "
                "about a resident without permission. Visits and phone calls "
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
            ("Being asked to leave: the only four reasons, and the right to appeal", [
                "<p>The brochure states a resident has the right to keep "
                "living in their facility, and that it &ldquo;can force you "
                "to leave&rdquo; only because the bill has not been paid, "
                "the resident is dangerous to themselves or others, their "
                "medical needs cannot be met there, or the facility closes. "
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
                "written discharge notice already issued, and that a "
                "facility must hold a bed for a resident hospitalized more "
                "than 10 days once one becomes available. A private-pay "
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
                "TRS)</strong>. The brochure separately names the Central "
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
        "slug": "va-nursing-home-and-respite-care",
        "bridge": ("Knowing that the VA will provide or pay for nursing home and "
               "respite care answers how your veteran parent gets that care. It "
               "does not answer whether a VA pension is still the better way to "
               "pay for assisted living instead."),
        "reviewed": "2026-11-05",
        "title": "VA Nursing Home Care and Respite Care, Explained",
        "h1": "Can the VA provide nursing home care, or give a family caregiver a break?",
        "desc": ("VA.gov describes three nursing home settings a veteran can use "
                 "directly, plus a Respite Care benefit that gives a family "
                 "caregiver a break &mdash; a different path from the Veterans "
                 "Pension. What VA will and will not pay for, in VA.gov's own "
                 "words."),
        "intent": "benefits question",
        "answer": ("<strong>Yes, through VA's own long-term care programme "
                   "&mdash; a different path from the Veterans Pension.</strong> "
                   "VA.gov describes three nursing home settings a veteran can "
                   "use (VA Community Living Centers, VA-contracted Community "
                   "Nursing Homes, and state-run Veterans Homes), plus a Respite "
                   "Care benefit that pays for short-term care so a family "
                   "caregiver can rest. Eligibility turns on enrolment in VA "
                   "health care, clinical need, and &mdash; for nursing home "
                   "care specifically &mdash; service-connected disability "
                   "status and income. VA.gov is explicit about one limit many "
                   "families miss: it does not pay room and board for assisted "
                   "living or an adult family home."),
        "sources": srcs("va_ltc_new", "va_clc", "va_respite", "va_ltc_overview",
                        "idph_vet_homes"),
        "body": [
            ("Three places VA provides nursing home care directly", [
                "<p>Many families assume VA only ever writes a pension cheque. "
                "VA.gov&rsquo;s long-term care page instead describes three "
                "separate nursing home settings a veteran can actually live in, "
                "each arranged differently: a VA-run <strong>Community Living "
                "Center</strong>, &ldquo;designed to feel like home&rdquo;; a "
                "<strong>Community Nursing Home</strong> &mdash; a non-VA "
                "facility that VA contracts with; and a <strong>State Veterans "
                "Home</strong>, which is state-owned and managed.</p>",
                "<p>VA&rsquo;s own page for the first of these is direct about "
                "what it is: &ldquo;A Community Living Center (CLC) is a VA "
                "Nursing Home.&rdquo; It offers nursing-home-level care, "
                "including skilled nursing and help with daily activities, and "
                "the page says CLCs aim to resemble &ldquo;home&rdquo; as much "
                "as possible, with family-friendly visiting, room decorating "
                "and pets allowed.</p>",
                "<p>Eligibility for any of the three runs through the same "
                "gate. VA.gov states that nursing home care is provided "
                "&ldquo;IF you meet certain eligibility criteria involving "
                "your service-connected status, level of disability, and "
                "income,&rdquo; on top of being enrolled in the VA health "
                "system and &ldquo;medically and psychiatrically "
                "stable.&rdquo; Clinical need and whether a bed is actually "
                "available where your parent lives both factor in too "
                "&mdash; none of this is a guarantee of a particular "
                "setting.</p>",
            ]),
            ("Respite care: a break for the family caregiver, not just the veteran", [
                "<p>VA.gov&rsquo;s newer page describes Respite Care simply as "
                "a benefit a veteran &ldquo;may be able to get&rdquo; that "
                "&ldquo;gives your family caregiver a break.&rdquo; Its older "
                "Geriatrics and Extended Care page is more specific about who "
                "it is for: veterans who need help with daily activities, or "
                "whose caregiver is isolated or under strain.</p>",
                "<p>It comes in two forms. <strong>Home Respite Care</strong> "
                "covers &ldquo;a person to come to a Veteran&rsquo;s "
                "home,&rdquo; or the veteran attending an adult day health "
                "care programme instead. <strong>Nursing Home Respite "
                "Care</strong> is a stay &ldquo;in a VA Community Living "
                "Center or a community nursing home,&rdquo; which VA.gov says "
                "&ldquo;should be scheduled in advance.&rdquo;</p>",
                "<p>VA.gov&rsquo;s eligibility rule: &ldquo;All enrolled "
                "Veterans are eligible for Respite Care IF they meet the "
                "clinical criteria for the service and it is "
                "available.&rdquo; Availability varies by location, and if "
                "the respite is delivered by a community agency, adult day "
                "health centre or nursing home rather than VA itself, the "
                "veteran also has to meet separate community care "
                "eligibility rules.</p>",
                "<p>This guide could not find a stated annual day limit for "
                "Respite Care on either VA.gov page it read, so it will not "
                "publish one. Ask your VA social worker or case manager what "
                "is actually available at your parent&rsquo;s facility before "
                "assuming a figure you may have seen elsewhere.</p>",
            ]),
            ("What VA will not pay for: assisted living and adult family homes", [
                "<p>This is the limit that catches families off guard. VA.gov "
                "states it without qualification: &ldquo;The VA does not pay "
                "for room and board in residential settings such as Assisted "
                "Living or Adult Family Homes.&rdquo; Those settings have "
                "their own, separate eligibility rules, and a veteran living "
                "in one may still be able to receive some of VA&rsquo;s home "
                "and community-based services there.</p>",
                "<p>VA.gov adds that it does not run, staff or pay for these "
                "settings, but it does inspect and approve each one it refers "
                "a veteran to, and VA benefits may still help pay for extra "
                "services received there, such as a visit from a VA provider "
                "&mdash; a narrower role than VA plays for a Community Living "
                "Center, where VA is the licensed operator.</p>",
                '<p>This is exactly the gap <a href="/guides/'
                'va-aid-and-attendance-benefit/">Aid and Attendance</a> is '
                "built to fill: a cash pension a family can put toward the "
                '<a href="/guides/assisted-living-cost-illinois/">cost of '
                "assisted living</a> that VA itself will not cover "
                "directly.</p>",
            ]),
            ("Other home and community services VA names", [
                "<p>VA&rsquo;s older long-term care overview lists &ldquo;"
                "Services at Home and in the Community&rdquo; available to "
                "&ldquo;all enrolled Veterans&rdquo; who have a clinical need "
                "and local availability: Geriatric Evaluation, Adult Day "
                "Health Care, Homemaker and Home Health Aide Care, Respite "
                "Care, and Skilled Home Health Care.</p>",
                "<p>Its newer page describes two of these in more detail. "
                "<strong>Adult Day Health Care</strong> is a daytime "
                "programme offering &ldquo;social activities, companionship, "
                "and recreation&rdquo; along with care and support. "
                "<strong>Home-Based Primary Care</strong> sends &ldquo;a VA "
                "healthcare team, led by a VA doctor, who provides "
                "services&rdquo; in the home, such as nursing care and "
                "physical therapy.</p>",
                "<p>Neither VA.gov page this guide read describes what "
                "Homemaker and Home Health Aide Care or Skilled Home Health "
                "Care actually involve beyond their names, so this guide will "
                "not guess. Ask a VA social worker which of these are "
                "available near your parent.</p>",
            ]),
            ("What it costs", [
                "<p>VA.gov&rsquo;s long-term care overview states one date "
                "plainly: &ldquo;Long term care copays are not charged until "
                "the 22nd day of care.&rdquo; After that, a Community Living "
                "Center stay can mean a copay &ldquo;based on your VA "
                "service-connected disability status and financial "
                "information,&rdquo; and a VA social worker or case manager "
                "can tell you the amount.</p>",
                "<p>Hospice care is treated differently wherever it is "
                "delivered: VA.gov states &ldquo;Copays are NOT charged for "
                "Hospice Care provided in any setting.&rdquo; For anything VA "
                "does not cover, its newer page points families toward "
                "Medicaid, Medicare, or their own private insurance.</p>",
                "<p>This guide has not verified how a VA pension interacts "
                "with a Community Living Center copay &mdash; that depends on "
                "income and disability rules only VA can apply to one "
                "person&rsquo;s file, so it will not guess at the result. Ask "
                "the social worker handling the Application for Extended Care "
                "Benefits.</p>",
            ]),
            ("How to apply", [
                "<p>VA.gov&rsquo;s instruction is the same across Community "
                "Living Center care, community nursing home care and Respite "
                "Care: contact your VA social worker or case manager and "
                "complete <strong>VA Form 10-10EC, Application for Extended "
                "Care Benefits</strong>. That is what sets the copay amount, "
                "and the social worker can also help find a facility and make "
                "arrangements.</p>",
            ]),
            ("Illinois also runs its own State Veterans Homes", [
                "<p>The &ldquo;State Veterans Home&rdquo; option on VA&rsquo;s "
                "own list has a local version. The Illinois Department of "
                "Public Health states that the Illinois Department of "
                "Veterans&rsquo; Affairs runs &ldquo;all four Illinois "
                "Veterans&rsquo; Homes,&rdquo; and that &ldquo;each Home is "
                "licensed by IDPH and certified by the US Department of "
                "Veterans Affairs Medical Center of jurisdiction.&rdquo; IDPH "
                "describes the homes as &ldquo;fully staffed by long-term "
                "care professionals and volunteers from veteran service "
                "organizations and the local community,&rdquo; coordinating "
                "with the local health care community for each resident&rsquo;"
                "s health needs.</p>",
                "<p>One protection IDPH names specifically: under Public Act "
                "100-0632, if two or more residents in a home are diagnosed "
                "with an infectious disease within a month or less, the home "
                "must notify residents, their emergency contacts, the "
                "Illinois Department of Veterans&rsquo; Affairs and IDPH "
                "within 24 hours of the second diagnosis, and post a notice "
                "near its main entrance.</p>",
                "<p>This guide could not verify the homes&rsquo; locations, "
                "admission requirements or cost &mdash; the Illinois "
                "Department of Veterans&rsquo; Affairs&rsquo;s own site did "
                "not load while researching this guide, and the IDPH page "
                "does not restate that detail. Contact the Illinois "
                "Department of Veterans&rsquo; Affairs directly before "
                "assuming a location or a figure found elsewhere.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This site now covers three separate VA paths, and they "
                "are not interchangeable. "
                '<a href="/guides/va-aid-and-attendance-benefit/">Aid and '
                "Attendance</a> is a cash pension a veteran or surviving "
                "spouse spends on any kind of care, including assisted "
                'living. <a href="/guides/va-veteran-directed-care-program/">'
                "Veteran Directed Care</a> is a budget a veteran controls to "
                "hire their own help at home. This guide is the third: VA "
                "directly providing or paying for nursing home, respite and "
                "other care itself, under its own eligibility rules rather "
                "than a pension calculation.</p>",
                "<p>If the open question in your family is which level of "
                "care your parent actually needs, rather than which VA "
                'programme pays for it, the <a href="/">free six-question '
                "assessment</a> on this site walks through that separately. "
                "It asks for no name, no email and no phone number, and your "
                "answers never leave your device.</p>",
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
        "reviewed": "2026-11-06",
        "title": "Does Medicare Pay for a Home Health Aide or Nurse at Home?",
        "h1": "Does Medicare pay for a home health aide or nurse at home?",
        "desc": ("Medicare pays $0 for a covered home health visit, but only while a "
                 "doctor-ordered skilled need and homebound status both hold &mdash; "
                 "and a home health aide alone, with no skilled care alongside it, is "
                 "never covered. Here is exactly what qualifies."),
        "intent": "coverage question",
        "answer": ("<strong>Only for skilled care, and only while your parent is "
                   "homebound.</strong> Medicare pays <strong>$0</strong> for a "
                   "covered home health visit from a Medicare-certified agency, but it "
                   "will only start one when a doctor who has examined your parent in "
                   "person orders <em>intermittent, skilled</em> nursing or therapy "
                   "and confirms your parent is homebound. A home health aide for "
                   "bathing, feeding or help walking is covered only alongside that "
                   "skilled care &mdash; Medicare does not pay for an aide, or for "
                   "ongoing personal care, by itself."),
        "sources": srcs("mhha", "mcosts"),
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
                "intermittent, and <strong>only while you are also receiving</strong> "
                "skilled nursing or therapy. Examples given are bathing, feeding and "
                "help with walking</li>"
                "<li><strong>Injectable osteoporosis drugs</strong> for women who meet "
                "certain criteria</li>"
                "<li><strong>Durable medical equipment and medical supplies</strong> "
                "for use at home</li></ul>",
                "<p>Read that aide line again: it is covered <strong>only while</strong> "
                "skilled nursing, physical therapy, speech-language pathology or "
                "occupational therapy is also happening. The next two sections explain "
                "why that single word decides so much of what follows.</p>",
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
                "parent is normally unable to leave home, and leaving takes a "
                "considerable and taxing effort. Medical treatment and short, "
                "infrequent non-medical absences &mdash; the page gives religious "
                "services as an example &mdash; are allowed without losing homebound "
                "status, and so is adult day care</li>"
                "<li><strong>A face-to-face encounter.</strong> &ldquo;A doctor or "
                "other provider (like a nurse practitioner) must see you in person and "
                "confirm you need home health care&rdquo; &mdash; this cannot be done "
                "by chart review alone</li>"
                "<li><strong>A doctor&rsquo;s order</strong>, carried out by a "
                "Medicare-certified home health agency</li></ul>",
                "<p>Occupational therapy has its own rule worth knowing: it &ldquo;must "
                "first be ordered along with nursing, physical therapy, or "
                "speech-language pathology&rdquo; &mdash; but once that has happened, "
                "it &ldquo;can continue on its own&rdquo; even after the service that "
                "started it ends.</p>",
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
                "<p>Before giving you anything outside the covered benefit, the agency "
                "is required to tell you &mdash; verbally and in writing, in advance "
                "&mdash; what Medicare will not pay for, using a notice called an "
                "Advance Beneficiary Notice. Ask for it in writing before agreeing to "
                "anything the agency describes as extra.</p>",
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
        "slug": "va-caregiver-support-program",
        "bridge": ("Qualifying for a VA caregiver stipend is a question about the "
               "family&rsquo;s own finances. It says nothing about whether the care "
               "a parent needs has already moved past what one caregiver, paid or "
               "not, can safely provide alone."),
        "reviewed": "2026-11-07",
        "title": "Can a Family Caregiver Get Paid by the VA to Care for a Veteran at Home?",
        "h1": "Can a family caregiver get paid by the VA to care for a veteran at home?",
        "desc": ("VA.gov describes a programme that pays a monthly stipend to a "
                 "family member who is already caring for a veteran at home. Who "
                 "the veteran and the caregiver each have to be, what a stipend "
                 "comes with, and the separate programme for everyone else, in "
                 "VA.gov&rsquo;s own words."),
        "intent": "benefits question",
        "answer": ("<strong>Sometimes, through the Program of Comprehensive Assistance "
                   "for Family Caregivers (PCAFC)</strong> &mdash; a VA programme that "
                   "pays a monthly stipend directly to a family member who provides a "
                   "veteran&rsquo;s personal care at home. It depends on the "
                   "veteran&rsquo;s disability rating and care need, and on who the "
                   "caregiver is. A family caregiver who does not qualify is not shut "
                   "out entirely: VA.gov describes a second, wider programme with no "
                   "stipend but no relationship or disability-rating test either."),
        "sources": srcs("va_pcafc", "va_pgcss", "va_caregiver_compare",
                        "va_caregiver_benefits", "va_aa"),
        "body": [
            ("Two programmes, and only one of them pays the caregiver", [
                "<p>Families researching VA help with senior care usually find "
                '<a href="/guides/va-aid-and-attendance-benefit/">Aid and Attendance</a> '
                "first &mdash; a cash benefit paid to the veteran. This is a different "
                "benefit, paid to the person doing the caregiving. VA.gov runs two "
                "separate caregiver programmes, and the distinction is the whole point "
                "of this guide: the <strong>Program of Comprehensive Assistance for "
                "Family Caregivers (PCAFC)</strong> is the one with a stipend, and it "
                "has real eligibility gates on both sides &mdash; the veteran and the "
                "caregiver. The <strong>Program of General Caregiver Support Services "
                "(PGCSS)</strong> has none of those gates, and none of the stipend "
                "either. VA.gov states plainly that a family caregiver who does not "
                "qualify for PCAFC &ldquo;may still be able to get support and "
                "resources through the Program of General Caregiver Support Services "
                "(PGCSS).&rdquo;</p>",
            ]),
            ("What the veteran has to qualify as, for PCAFC", [
                "<p>VA.gov lists four requirements for the veteran, and the way it is "
                "written, every one of them has to hold:</p>",
                "<ul class=\"res__list\">"
                "<li>&ldquo;The Veteran has a VA disability rating (individual or "
                "combined) of 70% or higher&rdquo;</li>"
                "<li>&ldquo;The Veteran was discharged from the U.S. military or has a "
                "date of medical discharge&rdquo;</li>"
                "<li>&ldquo;The Veteran needs at least 6 months of continuous, "
                "in-person personal care services&rdquo;</li>"
                "<li>&ldquo;The Veteran needs to be enrolled in VA healthcare&rdquo;"
                "</li></ul>",
                "<p>VA.gov describes that personal care need as covering &ldquo;health "
                "and well-being&rdquo;, help with &ldquo;daily needs like feeding, "
                "bathing, and dressing&rdquo;, and &ldquo;safety, protection, or "
                "instruction&rdquo; in the veteran&rsquo;s own environment &mdash; a "
                "wide definition that reaches well beyond a single disabling injury. "
                "Notably, the page does not name a particular injury, illness or era "
                "of service as a requirement; the gate is the disability rating and the "
                "care need, not what caused either one.</p>",
                "<p>An active-duty service member facing a medical discharge does not "
                "have to wait for separation to start the process: VA.gov says that "
                "person &ldquo;must apply for VA health care before or after applying "
                "for caregiver assistance&rdquo; &mdash; the two applications can run in "
                "either order.</p>",
            ]),
            ("Who can be the paid caregiver", [
                "<p>VA.gov&rsquo;s own requirements for the caregiver are short:</p>",
                "<ul class=\"res__list\">"
                "<li>&ldquo;You must be at least 18 years old.&rdquo;</li>"
                "<li>&ldquo;You&rsquo;re a spouse, son, daughter, parent, stepfamily "
                "member, or extended family member of the Veteran, or&rdquo;</li>"
                "<li>&ldquo;You live full time with the Veteran, or you&rsquo;re "
                "willing to live full time with the Veteran&rdquo;</li></ul>",
                "<p>That second bullet is an &ldquo;or&rdquo;, in VA.gov&rsquo;s own "
                "layout, not an &ldquo;and&rdquo; stacked on top of the family "
                "relationship &mdash; someone willing to move in and provide the care "
                "can qualify as a caregiver even outside the listed family "
                "categories. A veteran can also have more than one approved caregiver "
                "at once: VA.gov&rsquo;s benefits list is written for &ldquo;eligible "
                "primary and secondary family caregivers&rdquo;, and the stipend below "
                "is reserved for the one designated primary.</p>",
            ]),
            ("What a primary caregiver actually receives", [
                "<p>VA.gov splits the benefit list in two. Every approved caregiver, "
                "primary or secondary, can receive:</p>",
                "<ul class=\"res__list\">"
                "<li>&ldquo;Caregiver education and training&rdquo;</li>"
                "<li>&ldquo;Mental health counseling&rdquo;</li>"
                "<li>&ldquo;Certain travel benefits when traveling with the Veteran to "
                "receive care&rdquo;</li></ul>",
                "<p>A <strong>primary</strong> family caregiver &mdash; VA.gov&rsquo;s "
                "wording is &ldquo;eligible primary family caregivers may also receive "
                "these benefits&rdquo; &mdash; can additionally get:</p>",
                "<ul class=\"res__list\">"
                "<li>&ldquo;A monthly stipend (payment).&rdquo;</li>"
                "<li>Access to CHAMPVA health coverage, for a caregiver who lacks other "
                "health coverage</li>"
                "<li>&ldquo;Free legal and financial planning assistance related to the "
                "needs of the injured Veteran.&rdquo;</li>"
                "<li>&ldquo;At least 30 days of respite care per year.&rdquo;</li>"
                "<li>&ldquo;Access to telehealth therapy sessions through&rdquo; the "
                "programme&rsquo;s virtual psychotherapy service for caregivers</li>"
                "</ul>",
                "<p>Primary caregivers must also enrol in direct deposit to actually be "
                "paid, through VA&rsquo;s own customer engagement portal.</p>",
            ]),
            ("A figure this guide will not guess at", [
                "<p>Families will want to know how large the stipend actually is. This "
                "guide read VA.gov&rsquo;s own PCAFC page looking for a dollar figure "
                "or a formula, and found neither &mdash; the page states that the "
                "stipend exists and how it is paid, not how it is calculated or what a "
                "typical amount looks like. Anything quoting a specific dollar figure "
                "for this stipend is not coming from the page this guide could find. "
                "Ask the caregiver support team handling the application what the "
                "assessed amount would actually be.</p>",
            ]),
            ("If PCAFC does not fit: the Program of General Caregiver Support Services", [
                "<p>This is the programme for everyone else, and it is far easier to "
                "qualify for. VA.gov&rsquo;s own conditions: &ldquo;You care for a "
                "Veteran who is enrolled in VA health care&rdquo;, &ldquo;You provide "
                "personal care services to the Veteran&rdquo;, and &ldquo;You want to "
                "connect with other caregivers, get more support from a professional "
                "care team, or grow your skills as a caregiver.&rdquo; There is no "
                "disability-rating threshold, no family-relationship requirement and no "
                "stipend.</p>",
                "<p>What it offers instead, in VA.gov&rsquo;s own list: &ldquo;Peer "
                "support mentoring&rdquo;, &ldquo;Skills training&rdquo;, "
                "&ldquo;Coaching&rdquo;, &ldquo;Telephone support&rdquo;, &ldquo;Online "
                "programs&rdquo;, and &ldquo;Referrals to available resources.&rdquo; "
                "To enrol, VA.gov says to contact the caregiver support team or "
                "coordinator at the nearest VA facility, or ask the veteran&rsquo;s VA "
                "health care team for a referral; the veteran has to agree to be cared "
                "for by that person and be listed with them in their health record.</p>",
            ]),
            ("How to apply for PCAFC", [
                "<p>VA.gov describes one joint process for the veteran and the "
                "caregiver together: &ldquo;You and the Veteran will need to apply "
                "together and participate in an application process&rdquo;, filling "
                "out &ldquo;a joint Application for the Program of Comprehensive "
                "Assistance for Family Caregivers (VA Form 10-10CG)&rdquo;, both signed "
                "and dated. VA.gov lists three ways to submit it: online, by mail to "
                "the 10-10CG Evidence Intake Center, PO Box 5154, Janesville, WI "
                "53547-5154, or in person &mdash; &ldquo;bring your completed VA Form "
                "10-10CG to the caregiver support team at your nearest VA medical "
                "center.&rdquo; VA.gov adds one instruction worth repeating exactly: "
                "&ldquo;Don&rsquo;t send medical records along with your "
                "application.&rdquo;</p>",
                "<p>After that, VA.gov sets its own clock: &ldquo;We&rsquo;ll assign "
                "you as a caregiver no later than 90 days after we get your "
                "application&rdquo;, with a home-care assessment and required training "
                "along the way. Once assigned, wellness check-ins happen &ldquo;at "
                "least once every 120 days, with 1 annual visit to the Veteran&rsquo;s "
                "home.&rdquo; A decision an applicant disagrees with can be appealed: "
                "VA.gov states &ldquo;you have options to appeal or request a review of "
                "the decision.&rdquo;</p>",
                "<p>For either programme, VA.gov lists a national Caregiver Support "
                "Line &mdash; <strong>855-260-3274</strong> &mdash; alongside a "
                "Telecommunications Relay Services number for TTY users, "
                "<strong>711</strong>. This guide could not confirm the line&rsquo;s "
                "hours on a VA.gov page it read, so it leaves them out rather than "
                "repeat a number found only on a facility page.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This is a fourth, distinct VA path alongside the three this site "
                "already covers. "
                '<a href="/guides/va-aid-and-attendance-benefit/">Aid and Attendance</a> '
                "pays the veteran or surviving spouse a pension they can spend on any "
                "kind of care. "
                '<a href="/guides/va-veteran-directed-care-program/">Veteran Directed '
                "Care</a> gives the veteran a budget to hire outside help, which can "
                "include a family member, but is not itself a caregiver stipend. "
                '<a href="/guides/va-nursing-home-and-respite-care/">VA nursing home '
                "and respite care</a> is VA providing or paying for care directly. This "
                "programme is the one that pays a family caregiver&rsquo;s own stipend "
                "for care they are already giving. This guide has not verified whether "
                "a veteran parent can draw on more than one of these at the same time "
                "&mdash; VA.gov did not state that plainly on any page this guide read, "
                "so it will not guess. Ask a VA social worker about your specific "
                "situation.</p>",
                "<p>Illinois separately runs its own caregiver support programme, open "
                "to any family caregiver regardless of whether the person they care for "
                "is a veteran &mdash; see "
                '<a href="/guides/illinois-family-caregiver-support-program/">Is there '
                "help for the caregiver, not just the parent, in Illinois?</a> The two "
                "are not the same programme and this guide has not checked whether a "
                "household can use both.</p>",
                "<p>If the open question in your family is whether a parent&rsquo;s "
                "care needs have already moved past what one caregiver can provide at "
                'home, rather than how to fund the caregiver, the <a href="/">free '
                "six-question assessment</a> on this site walks through that "
                "separately. It asks for no name, no email and no phone number, and "
                "your answers never leave your device.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-pace-program",
        "bridge": ("PACE is worth understanding even where it does not yet reach, "
               "because the question it answers &mdash; can my parent get full "
               "medical and personal care without leaving home &mdash; is the "
               "same question every setting on this site is trying to answer."),
        "reviewed": "2026-11-08",
        "title": "What Is PACE, and Can a Parent in Evanston Use It?",
        "h1": "What is PACE, and can a parent in Evanston use it?",
        "desc": ("PACE pays for full medical and personal care so an older adult "
                 "can stay out of a nursing home, but Illinois only runs it in "
                 "five regions so far. What the state's own page says, and "
                 "whether Evanston is one of them."),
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
                "they need. The page names prescription drugs, adult day care with "
                "meals and recreational therapy, and transportation to the PACE centre "
                "and to medical appointments among the services included.</p>",
                "<p>Cost depends on what the participant already has. With Medicaid, "
                "there is <strong>no monthly premium</strong> for the long-term-care "
                "part of the benefit. With Medicare but no Medicaid, cost depends on "
                "whether the person has Part A and/or Part B, and includes a premium "
                "for the long-term-care portion plus a separate Part D drug premium. "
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
                "Health at Stella's Place for East St. Louis. The page gives no launch "
                "date for any of them, and describes Kinship specifically as &ldquo;a "
                "new entrant into the Illinois health care delivery system&rdquo; "
                "&mdash; so a family calling any of these should ask directly whether it "
                "is actually taking participants yet, rather than assume active service "
                "from being named on the list.</p>",
                "<p>HFS's own zip-code search is how the state tells a family whether "
                "PACE reaches them, and the tool itself warns up front that PACE "
                "&ldquo;may not be available in your area.&rdquo; This guide checked it "
                "directly: none of Evanston's residential zip codes &mdash; 60201, "
                "60202, 60203 and 60208 &mdash; appear on that list. Southern Cook "
                "County is the nearest named region, but its zip-code listing does not "
                "reach Evanston.</p>",
            ]),
            ("A figure this guide will not guess at", [
                "<p>Families will want to know what the Medicare-only premium actually "
                "costs. Medicare.gov states plainly that it depends on whether a person "
                "has Part A and/or Part B, and that a separate Part D premium applies "
                "too &mdash; but the page gives no dollar figure or formula for either "
                "one, anywhere this guide could find. A premium that varies by "
                "organisation and by an individual's own Medicare status is not a "
                "number this guide can publish responsibly, so it will not estimate "
                "one. The page is also silent on what happens to a separate Medigap "
                "policy if someone joins PACE. Ask the specific PACE organisation "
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
        "slug": "illinois-home-caregiver-background-check",
        "bridge": ("Confirming someone is legally allowed to do this work is a "
               "different question from knowing whether paid help at home is the "
               "right level of care for your parent in the first place."),
        "reviewed": "2026-11-09",
        "title": "Is It Safe to Hire a Caregiver Directly for Your Parent in Illinois?",
        "h1": "Is it safe to hire a caregiver directly for your parent in Illinois?",
        "desc": ("Going through a licensed Illinois home care agency and hiring "
                 "someone directly are not the same arrangement. One runs a "
                 "background check for you. The other, the state says, is on you "
                 "&mdash; and names the free tool that does it."),
        "intent": "how-to / safety",
        "answer": ("<strong>It can be, but Illinois puts the work on you if you skip "
                   "an agency.</strong> The Illinois Department on Aging draws the "
                   "line plainly: an agency-employed caregiver has their background "
                   "check, training and supervision handled by the agency, while a "
                   "family that hires someone directly is told to "
                   "&ldquo;check the IDPH Healthcare Worker Registry before "
                   "hiring.&rdquo; That registry records background-check status and "
                   "any administrative finding of abuse, neglect or misappropriation "
                   "of property against a direct-care worker &mdash; it is free, and "
                   "it is the one check this guide found Illinois actually telling "
                   "families to make themselves."),
        "sources": srcs("idoa_inhome", "dph_hcwr", "dph_home_services_faq"),
        "body": [
            ("Two ways to bring a caregiver into the house", [
                "<p>The Illinois Department on Aging's own page on in-home care "
                "splits this into two arrangements, and the difference is who is "
                "responsible for vetting the person who will be alone with your "
                "parent. For an <strong>agency-employed caregiver</strong>, the page "
                "states plainly: &ldquo;the agency handles background checks, "
                "training, and supervision.&rdquo; For a <strong>directly hired "
                "caregiver</strong> &mdash; someone a family finds and pays without "
                "going through an agency &mdash; the same page's instruction is just "
                "as plain: &ldquo;check the IDPH Healthcare Worker Registry before "
                "hiring.&rdquo;</p>",
                "<p>Neither arrangement is wrong. But only one of them comes with the "
                "check already done for you.</p>",
            ]),
            ("What a licensed Illinois home care agency actually is", [
                "<p>The Department on Aging's page describes three kinds of agency "
                "the Illinois Department of Public Health (IDPH) licenses, and they "
                "are not interchangeable. A <strong>Home Services Agency</strong> "
                "provides non-medical personal care and is paid for out of pocket, "
                "for a client of any age. A <strong>Home Nursing Agency</strong> "
                "provides skilled nursing as prescribed. A <strong>Home Health "
                "Agency</strong> provides skilled nursing plus physical, occupational "
                "and speech therapy, and Medicare, Medicaid or private insurance may "
                "cover it. IDPH's own licensing FAQ for Home Services Agencies "
                "confirms the licence sits under &ldquo;Home Health, Home Services, "
                "and Home Nursing Agency Code, 77 Ill. Adm. Code 245.&rdquo;</p>",
                "<p>This is a separate question from the "
                '<a href="/guides/illinois-community-care-program/">Community Care '
                "Program</a>, which pays an agency to deliver in-home service to an "
                "eligible older adult at no out-of-pocket cost. This guide is about "
                "a family arranging and paying for care itself, inside or outside "
                "that programme.</p>",
            ]),
            ("If you hire directly, the state puts the check on you", [
                "<p>IDPH describes the Health Care Worker Registry as a list of "
                "&ldquo;individuals with a background check conducted pursuant to "
                "the Health Care Worker Background Check Act,&rdquo; 225 ILCS 46. "
                "The registry shows background-check status, training information "
                "for certified nursing assistants and other health care workers, and "
                "&mdash; in IDPH's own words &mdash; &ldquo;displays administrative "
                "findings of abuse, neglect or misappropriations of property.&rdquo;</p>",
                "<p>The Act reaches the specific roles a family is most likely to be "
                "hiring for directly: IDPH names &ldquo;home health care aides, "
                "nurse aides, personal care assistants, private duty nurse "
                "aides,&rdquo; alongside similar direct-care roles and employees of "
                "licensed long-term care facilities who have contact with residents. "
                "Someone with a disqualifying conviction &ldquo;is prohibited from "
                "working in any of the above positions unless a waiver has been "
                "granted&rdquo; by IDPH, and the department states that an employer "
                "&ldquo;must verify registry status of an individual applying for "
                "the above positions&rdquo; before employment. The Department on "
                "Aging's own page extends that same check to a family hiring "
                "directly, not only to a formal employer.</p>",
                "<p>IDPH names the registry's public search as the way to do this, "
                "reachable through the &ldquo;Search the Health Care Worker "
                "Registry&rdquo; link on its own registry page.</p>",
            ]),
            ("What this guide could not verify, and will not guess at", [
                "<p>The IDPH page this guide read describes what the registry "
                "contains, but it does not define what a &ldquo;work eligible&rdquo; "
                "or &ldquo;not work eligible&rdquo; result actually means, and it "
                "does not walk through what information the search tool asks for. "
                "This guide did not open the search tool itself, so it will not "
                "describe its screens or guess at how to read a result. Read "
                "whatever the tool shows you literally, and call IDPH if a result is "
                "unclear rather than assuming what it means.</p>",
                "<p>This guide also could not find a current public list of licensed "
                "Illinois home care agencies to check a company itself against, "
                "separate from checking an individual worker. Ask an agency for its "
                "licence information directly, or confirm it with IDPH, rather than "
                "assuming a name or a listing found elsewhere is current.</p>",
            ]),
            ("If something goes wrong after you have hired someone", [
                "<p>A concern about a licensed Home Services, Home Nursing or Home "
                "Health agency goes to IDPH. A concern about abuse, neglect or "
                "exploitation of a parent living at home &mdash; whether the "
                "caregiver came from an agency or was hired directly &mdash; is a "
                "different channel, covered in full in "
                '<a href="/guides/illinois-elder-abuse-reporting/">What to do about '
                "suspected elder abuse or neglect at home in Illinois</a>. This guide "
                "is about the check you can make before any of that becomes "
                "necessary, not about what to do once it already has.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Checking a caregiver is a narrower question than choosing how "
                "your parent gets help at home in the first place. For the "
                "state-funded route and who qualifies for it, see "
                '<a href="/guides/illinois-community-care-program/">Can my parent '
                "get paid help at home in Illinois?</a> If the honest answer is that "
                "staying at home no longer covers what your parent needs, "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a> sets out the alternatives.</p>",
                "<p>If you are not sure which of those describes your parent, the "
                '<a href="/">free six-question assessment</a> on this site walks '
                "through the specifics and shows the reasoning behind its answer. It "
                "asks for no name, no email and no phone number to see your results."
                "</p>",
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
        "desc": ("Local agencies contracted by Illinois train volunteers to budget, pay bills and even act as "
                 "a Social Security representative payee for an older adult who "
                 "can no longer manage money alone &mdash; but only through two "
                 "narrow eligibility paths, and only where a local Program Site "
                 "actually reaches. Here is what the state's own page says, and "
                 "what its own site list leaves out."),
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
                "warns a care facility may not take on &ldquo;without your "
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
        "slug": "illinois-home-care-ombudsman-program",
        "bridge": ("Knowing who to call when a paid home-care plan is going wrong "
               "is a different question from knowing whether your parent should "
               "still be living at home at all."),
        "reviewed": "2026-11-11",
        "title": "Illinois Home Care Ombudsman Program: Free Help When In-Home Care Isn't Working",
        "h1": "What to do when your parent's in-home care isn't working in Illinois",
        "desc": ("Illinois runs a free advocate for people getting paid help at home "
                 "through Medicaid, not just people living in a facility. Who it "
                 "serves, what it can do, and how to reach it."),
        "intent": "how-to / advocacy",
        "answer": ("If your parent gets home care through an Illinois Medicaid "
                   "managed care plan (a D-SNP) or one of four Home and Community "
                   "Based Services waivers &mdash; Persons who are Elderly, Persons "
                   "with Disabilities, Persons with Brain Injury, or Persons with "
                   "HIV or AIDS &mdash; the Illinois Department on Aging's "
                   "<strong>Home Care Ombudsman Program</strong> is a free, "
                   "confidential advocate for exactly this situation: a denial or "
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
                "page on it states that the Illinois Act on Aging was amended in "
                "2013 to authorize &ldquo;advocacy services outside of the "
                "long-term care setting,&rdquo; and that the program began "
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
                "different situation, covered in "
                '<a href="/guides/illinois-home-caregiver-background-check/">Is it '
                "safe to hire a caregiver directly in Illinois?</a> It advocates "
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
        "slug": "medicare-extra-help-prescription-drug-costs",
        "bridge": ("Paying less for a parent's prescriptions says nothing "
                   "about whether assisted living, home care or a nursing "
                   "home is the level of care they actually need."),
        "reviewed": "2026-11-12",
        "title": "Medicare Extra Help: Lowering a Parent's Prescription Drug Costs",
        "h1": "Does your parent qualify for Extra Help with Medicare drug costs?",
        "desc": ("Extra Help pays part or all of a Medicare Part D premium, "
                 "deductible and copay for people with limited income and "
                 "resources. Who qualifies automatically, the 2026 limits, "
                 "what it costs in 2027, and how to apply."),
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
                "and a resource limit of <strong>$36,100</strong>. The page "
                "notes that different limits apply in Alaska and Hawaii "
                "without stating the figures, and links out to its own "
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
                "Senior Health Insurance Program counselors</a> can also help "
                "fill out the application at no charge.</p>",
                "<p>Applying for Extra Help and a Medicare Savings Program "
                "can happen at the same time: the page states that Social "
                "Security &ldquo;will send information to your state to "
                "initiate an MSP application&rdquo; unless the applicant says "
                "not to on the Extra Help form itself. Once approved, Extra "
                "Help runs through 31 December regardless of a mid-year "
                "change in income, and someone who still meets the limits "
                "keeps it automatically into the next year &mdash; a notice "
                "only arrives if a parent no longer qualifies or is being "
                "moved to a different plan. Anyone can reapply at any time if "
                "income or resources change.</p>",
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
                "aren't enrolled in a Medicare drug plan yet,&rdquo; with "
                "money back available for covered drugs bought after the "
                "qualifying date if receipts are kept. The number given for "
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
        "slug": "va-home-based-primary-care-and-aide",
        "bridge": ("Knowing which VA programme sends help to the house is a "
               "different question from knowing whether a house, even with "
               "help, is still the safest place for your veteran parent."),
        "reviewed": "2026-11-23",
        "title": "VA Home-Based Primary Care and Home Health Aide Care, Explained",
        "h1": "Can the VA send a doctor or a home health aide to your veteran&rsquo;s house?",
        "desc": ("VA.gov names two separate home programmes for an eligible "
                 "veteran: a medical team that visits for ongoing care, and "
                 "a trained aide who helps with daily activities. What each "
                 "actually provides, in VA.gov's own words, and the gate "
                 "behind both."),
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
                "caregiver programmes</a> support the family member doing the caring, and one of them, the Program of Comprehensive Assistance for Family Caregivers, pays an eligible primary family caregiver a monthly stipend. Neither involves an outside aide or clinician visiting the veteran. Both VA pages say their service &ldquo;can be used in combination with other Home and Community Based Services&rdquo;. Ask the VA social worker which combination fits the veteran's assessed needs.</p>",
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
        "slug": "illinois-nursing-home-preadmission-screening",
        "bridge": ("Knowing that a screening is required is a different "
               "question from knowing whether a nursing home is even the "
               "setting your parent actually needs."),
        "reviewed": "2026-11-14",
        "title": "Pre-Admission Screening for an Illinois Nursing Home, Explained",
        "h1": "Does my parent need to be screened before moving into an Illinois nursing home?",
        "desc": ("Illinois requires a screening before anyone is admitted to a nursing "
                 "facility, regardless of how they are paying. What the screening "
                 "actually checks, who performs it, and what this guide could not "
                 "verify."),
        "intent": "how-to / process",
        "answer": ("<strong>Yes.</strong> An Illinois HFS provider notice states that "
                   "&ldquo;state statutes require that all persons age 18 or older "
                   "seeking admission to a nursing facility must be screened,&rdquo; and "
                   "says this applies regardless of income, assets, or funding source "
                   "&mdash; a private-pay admission is not exempt. Two separate checks "
                   "are involved: a <strong>Determination of Need (DON)</strong> "
                   "assessment of the functional need for nursing-facility-level care, "
                   "and a <strong>PASRR Level I screen</strong> for serious mental "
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
                "<p>The notice names several different screeners, depending on where "
                "the person is and what is being assessed. <strong>Care Coordination "
                "Units (CCUs)</strong> &mdash; contracted by the Illinois Department on "
                "Aging and described on the Department's own Community Care Program "
                "page as part of its &ldquo;Aging Network&rdquo; &mdash; conduct most "
                "Level I screens and DON assessments, both in hospitals and in the "
                "community.</p>",
                "<p>Hospital discharge planning staff can also carry out an OBRA Level I "
                "screen directly. In the community, DHS Division of Rehabilitation "
                "Services staff perform DON screens, while DHS Mental Health PASRR "
                "agents handle referrals from hospital psychiatric units and community "
                "mental health centres. Where a Level I screen suggests an intellectual "
                "or developmental disability rather than mental illness, an Independent "
                "Service Coordination entity contracted by the DHS Division of "
                "Developmental Disabilities handles the nursing-facility level-of-care "
                "determination instead.</p>",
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
                "applies &ldquo;regardless of income, assets, or funding source&rdquo;. "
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
                "person keeps the right to enter or remain in a nursing home if they "
                "can pay for the care, or qualify for state assistance, "
                "<strong>even if the screening finds they could live safely in the "
                "community</strong>. A DON result that says &ldquo;this person could "
                "manage at home with support&rdquo; is not, by itself, a reason a "
                "facility can turn your parent away or discharge them &mdash; it mainly "
                "governs whether Medicaid will pay, and it is also the moment a care "
                "coordinator may raise home and community-based alternatives worth "
                "hearing out before deciding.</p>",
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
                "hospital and a nursing home admission is being discussed as part of "
                "discharge planning, HFS's brochure says to ask the hospital nurse to "
                "contact the hospital's social service department, which can set the "
                "screening in motion directly rather than waiting for a CCU referral "
                "from outside.</p>",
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
        "slug": "illinois-fide-snp-explained",
        "bridge": ("Knowing which FIDE SNP plan now administers your parent&rsquo;s "
               "Medicare and Medicaid coverage is a different question from knowing "
               "whether the care it arranges is still the right amount of help."),
        "reviewed": "2026-11-15",
        "title": "Illinois FIDE SNP: What Replaced MMAI for Dual-Eligible Seniors",
        "h1": "What happened to my parent&rsquo;s MMAI plan, and what is a FIDE SNP?",
        "desc": ("Illinois ended the Medicare-Medicaid Alignment Initiative on 31 "
                 "December 2025 and replaced it with FIDE SNP plans on 1 January "
                 "2026. What moved automatically, who has to choose, and the one "
                 "contact detail this guide could not verify."),
        "intent": "benefits question / policy change",
        "answer": ("If your parent is enrolled in both Medicare and Medicaid "
                   "(&ldquo;dually eligible&rdquo;) in Illinois, the plan that used to "
                   "be called MMAI ended on <strong>31 December 2025</strong>. Illinois "
                   "HFS states that most MMAI members were "
                   "<strong>automatically enrolled</strong> in a Fully Integrated Dual "
                   "Eligible Special Needs Plan (<strong>FIDE SNP</strong>) run by the "
                   "same company, starting 1 January 2026 &mdash; except Blue Cross "
                   "Blue Shield, which is not offering one for 2026. A FIDE SNP combines "
                   "Medicare and Medicaid benefits in a single plan, the same way MMAI "
                   "did. Some people cannot enrol in one at all, and anyone already in a "
                   "nursing home or a home care waiver who wants to leave has a "
                   "different route than everyone else."),
        "sources": srcs("hfs_mmai_end", "hfs_managedcare", "hfs_fide_enroll",
                        "hfs_fide_info"),
        "body": [
            ("MMAI ended on 31 December 2025", [
                "<p>Illinois HFS states plainly: &ldquo;The Illinois Medicare-Medicaid "
                "Alignment Initiative (MMAI) program will end December 31, 2025.&rdquo; "
                "MMAI was the name Illinois used for over a decade for a managed-care "
                "plan that combined Medicare and Medicaid coverage for people eligible "
                "for both. HFS says the change happened because the federal Centers for "
                "Medicare & Medicaid Services (CMS) &ldquo;is requiring states with a "
                "MMAI program to convert to the D-SNP model.&rdquo;</p>",
                "<p>The replacement has a specific name, and HFS is explicit that it is "
                "the only version available here: &ldquo;FIDE SNPs will be the only type "
                "of D-SNP model available in Illinois.&rdquo; HFS describes a Fully "
                "Integrated Dual Eligible Special Needs Plan, or <strong>FIDE SNP</strong>, "
                "as &ldquo;a type of Medicare Advantage plan that provides both Medicare "
                "and Medicaid benefits through a single managed care plan&rdquo; &mdash; "
                "and says FIDE SNPs were chosen as the closest match to MMAI because they "
                "&ldquo;provide the same level of care coordination.&rdquo;</p>",
            ]),
            ("What moved automatically, and who has to choose instead", [
                "<p>What happened next depended on where your parent&rsquo;s coverage "
                "stood on 31 December 2025. HFS states that CMS &ldquo;will automatically "
                "enroll&rdquo; members of the four MMAI companies &mdash; Aetna, Humana, "
                "Meridian and Molina &mdash; &ldquo;in the Illinois FIDE SNP offered by "
                "these companies,&rdquo; effective 1 January 2026. If your parent&rsquo;s "
                "MMAI plan was with one of those four, nothing had to be chosen for "
                "coverage to continue, under the same company, as a FIDE SNP.</p>",
                "<p>Blue Cross Blue Shield is the one exception named on the page, and "
                "it is worth knowing about specifically: &ldquo;Blue Cross Blue Shield "
                "will not be offering a FIDE SNP for 2026.&rdquo; HFS also flags a "
                "letter some families may have already seen and should disregard: a "
                "&ldquo;11/3/2025 BCBS letter&rdquo; telling members they could stay on "
                "BCBS MMAI from 1 January 2026 &ldquo;should not have been sent,&rdquo; "
                "and HFS states those members &ldquo;do not have the opportunity to "
                "enroll in BCBS MMAI effective 1/1/2026.&rdquo; If your parent was on "
                "BCBS MMAI, that letter was wrong, and a different plan had to be "
                "chosen.</p>",
                "<p>Anyone who was dually eligible but <strong>not</strong> already in "
                "MMAI had a separate, earlier window: HFS states these members &ldquo;can "
                "enroll in any Illinois FIDE SNP or other forms of coverage beginning "
                "October 15, 2025.&rdquo;</p>",
            ]),
            ("Who cannot enrol in a FIDE SNP at all", [
                "<p>A FIDE SNP is not open to every Illinois Medicaid recipient, even "
                "a dually eligible one. HFS&rsquo;s own eligibility list requires &ldquo;"
                "receiving full Illinois Medicaid benefits&rdquo; in the AABD or "
                "FamilyCare category, being at least 21, having both Medicare Part A "
                "and Part B, living in the plan&rsquo;s service area, and being a "
                "citizen or lawfully present in the US.</p>",
                "<p>HFS then names several specific exclusions families researching "
                "long-term care should read carefully: someone is <strong>not</strong> "
                "eligible for a FIDE SNP if they are under 21, receive developmental "
                "disability institutional services or are in the related home and "
                "community-based services waiver, are in the <strong>Medicaid "
                "spend-down population</strong>, are in the Illinois Breast and Cervical "
                "Cancer program, are in partial-benefit Medicaid, or have Comprehensive "
                "Third Party Insurance. If your parent reached Medicaid eligibility "
                "through spend-down &mdash; covered in "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care, and what spend-down means</a> "
                "&mdash; a FIDE SNP is not an option for them regardless of what any "
                "letter about MMAI might have implied.</p>",
            ]),
            ("If your parent is in a nursing home or a home care waiver", [
                "<p>HFS&rsquo;s managed-care page for clients draws a specific line for "
                "this site&rsquo;s readers: members &ldquo;in a nursing facility or in "
                "certain Home and Community Based Services waivers&rdquo; who want to "
                "leave MMAI do not simply pick another Medicare plan &mdash; they "
                "&ldquo;must move to the HealthChoice Illinois program for MLTSS "
                "members instead.&rdquo; MLTSS stands for Medicaid Long Term Services "
                "and Supports. That is a different programme from the FIDE SNP "
                "enrolment process described above, and this guide did not research "
                "HealthChoice Illinois MLTSS itself &mdash; ask your parent&rsquo;s care "
                "coordinator or the CCU handling their waiver which route actually "
                "applies before assuming either one.</p>",
            ]),
            ("How to enrol, switch, or opt out", [
                "<p>HFS&rsquo;s enrolment page points families toward three channels, "
                "not one. The first is Medicare.gov itself: use its &ldquo;Find Plans "
                "Now&rdquo; tool, entering a zip code and selecting Medicaid when asked "
                "about help with costs, to compare the FIDE SNPs available there. The "
                "second is contacting a plan directly or visiting its website. The "
                "third is calling Medicare directly at <strong>1-800-MEDICARE "
                "(1-800-633-4227)</strong>, TTY 1-877-486-2048.</p>",
                "<p>Three enrolment windows govern timing. The annual Medicare "
                "<strong>Open Enrollment Period</strong> runs &ldquo;October 15 - "
                "December 7 of each year,&rdquo; with coverage starting the following "
                "1 January. Outside that window, someone eligible for a FIDE SNP &ldquo;"
                "can enroll once-per-month in a FIDE SNP using the Integrated Care "
                "SEP.&rdquo; A separate <strong>Dual/LIS SEP</strong> lets a member "
                "switch to Original Medicare with a standalone drug plan, or between "
                "standalone drug plans, once a month &mdash; but HFS states neither "
                "special enrolment period &ldquo;will allow enrollment into non-D-SNP "
                "Medicare Advantage Plans.&rdquo; One rule applies regardless of which "
                "window is used: &ldquo;Members cannot opt out of Medicare "
                "coverage.&rdquo;</p>",
                "<p>For changing which <em>Medicaid</em> managed care plan a client is "
                "in, rather than the Medicare side, HFS's enrolment page gives a "
                "separate number: the <strong>HFS Client Enrollment Broker</strong> at "
                "<strong>1-877-912-8880</strong>.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>Three things this guide read about but will not state as settled. "
                "First, cost: neither HFS page this guide fetched gives a premium, "
                "copay or dollar figure for a FIDE SNP &mdash; the pages describe "
                "Medicaid as &ldquo;helping with Medicare premiums and cost sharing&rdquo; "
                "for a dually eligible member without stating an amount, so this guide "
                "will not guess one. Second, a search result surfaced an email address "
                "for HFS questions about this change; this guide could not find that "
                "address stated on any HFS page it actually fetched and read, so it is "
                "not reprinted here &mdash; use the verified phone numbers above instead. "
                "Third, this guide read a January 2026 HFS notice describing enrolment "
                "data problems during the changeover that a manual reconciliation "
                "process was being built to fix; it did not find a later HFS page "
                "confirming that fix is complete, so if your parent&rsquo;s plan still "
                "looks wrong months later, that is worth raising directly with HFS or "
                "the plan rather than assuming it will resolve itself.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This site has already named a D-SNP once without stopping to "
                "explain it: "
                '<a href="/guides/illinois-home-care-ombudsman-program/">What to do '
                "when your parent's in-home care isn't working in Illinois</a> covers "
                "the free advocate for anyone &ldquo;enrolled in a Dual Eligible "
                "Special Needs Plan (D-SNP)&rdquo; &mdash; this guide is the explainer "
                "for what that plan actually is. If the open question instead is "
                "whether Illinois will help pay a Medicare premium at all, rather than "
                "which plan administers it, see "
                '<a href="/guides/illinois-medicare-savings-program/">Can Illinois help '
                "pay my parent's Medicare premium?</a></p>",
                "<p>None of this changes what level of care your parent actually needs "
                "&mdash; a FIDE SNP arranges and pays for care, it does not decide how "
                "much of it is right. The "
                '<a href="/">free six-question assessment</a> on this site asks for no '
                "name, no email and no phone number to see your results, and your "
                "answers never leave your device.</p>",
            ]),
        ],
    },

    {
        "slug": "medicare-durable-medical-equipment-coverage",
        "bridge": ("Knowing Medicare will pay most of the cost of a wheelchair or a "
               "hospital bed is a different question from knowing whether your "
               "parent's needs have already moved past what a piece of equipment "
               "at home can solve."),
        "reviewed": "2026-11-16",
        "title": "Medicare and Durable Medical Equipment: Wheelchairs, Walkers and Hospital Beds at Home",
        "h1": "Does Medicare pay for a wheelchair, walker or hospital bed at home?",
        "desc": ("Medicare Part B covers durable medical equipment for use at home, "
                 "but only from an enrolled supplier and only with a doctor's order "
                 "— and a power wheelchair carries an extra step most families never "
                 "hear about until the claim is denied."),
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
                   "first, and some require Medicare's prior approval before you "
                   "buy or rent."),
        "sources": srcs("mdme_wheelchairs", "mdme_hospitalbeds", "mdme_walkers",
                        "mdme_canes", "mdme_commodes"),
        "body": [
            ("The rule that applies to all of it", [
                "<p>Medicare.gov states the same condition on every one of its "
                "equipment pages, word for word: &ldquo;Part B covers medically "
                "necessary DME if your doctor or other health care provider orders "
                "it for use in your home.&rdquo; That single sentence is the gate "
                "for a wheelchair, a walker, a hospital bed, a cane or a commode "
                "chair alike &mdash; no order, no coverage, regardless of how "
                "obviously your parent needs the item.</p>",
                "<p>Once that order exists, the cost-sharing is also the same "
                "across every item: &ldquo;After you meet the Part B deductible, "
                "you pay 20% of the Medicare-approved amount (if your supplier "
                "accepts assignment).&rdquo; The Part B deductible is " +
                F["partB_deductible"] + " for 2026. That last clause &mdash; "
                "&ldquo;if your supplier accepts assignment&rdquo; &mdash; is not "
                "a formality, which is why it gets its own section below.</p>",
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
                "<li><strong>Commode chairs</strong> &mdash; covered as durable "
                "medical equipment on the same medical-necessity and home-use "
                "terms as the rest of the list</li></ul>",
                "<p>That cane exclusion is worth sitting with for a moment. Two "
                "items that look alike to a family &mdash; a mobility cane and a "
                "cane for someone who is blind &mdash; are covered differently "
                "because Medicare classifies one as DME and the other as an aid "
                "for a different purpose. The lesson is not about canes "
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
                "all rental months.&rdquo; Assignment is what caps what you owe at "
                "the 20% coinsurance on the Medicare-approved amount; a supplier "
                "who does not accept it can bill above that approved amount. Ask "
                "the question before the equipment is ordered, not after the first "
                "bill arrives.</p>",
            ]),
            ("Wheelchairs and scooters have an extra step", [
                "<p>Power wheelchairs and scooters carry a requirement the other "
                "items on this page do not. Medicare.gov's wheelchairs and "
                "scooters page states you must have &ldquo;a face-to-face "
                "examination and a written prescription from a treating "
                "provider&rdquo; before Medicare will cover one &mdash; a form "
                "filled out at a routine visit is not enough on its own.</p>",
                "<p>On top of that, the page states you &ldquo;may have to get "
                "prior approval&rdquo; for &ldquo;certain types of power "
                "wheelchairs,&rdquo; a step the supplier usually handles: "
                "&ldquo;Your supplier usually submits the request for you.&rdquo; "
                "Medicare can still say no &mdash; the page describes a denial "
                "where Medicare &ldquo;finds you don't medically need a power "
                "wheelchair or doesn't receive enough information.&rdquo; A "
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
        "slug": "illinois-medicaid-look-back-period",
        "bridge": ("Whether a past gift still counts against your parent today is "
               "a different question from whether assisted living, memory care "
               "or skilled nursing is the right fit for them now."),
        "reviewed": "2026-11-17",
        "title": "Illinois Medicaid's Five-Year Look-Back Period and Transfer Penalties, Explained",
        "h1": "Will giving money away affect my parent&rsquo;s Illinois Medicaid eligibility?",
        "desc": ("Illinois Medicaid reviews the five years before a long-term-care "
                 "application for gifts and transfers made for less than they were "
                 "worth. What can trigger a penalty period, what does not, and when "
                 "that penalty actually starts, read from Illinois HFS&rsquo;s own "
                 "brochure for long-term care applicants."),
        "intent": "worry / paying for care",
        "answer": ("<strong>It can.</strong> Illinois HFS reviews the "
                   "<strong>60 months (five years)</strong> before your parent "
                   "applies for nursing home, Supportive Living, or Department on "
                   "Aging in-home waiver services, and a gift or a sale for less "
                   "than something was worth during that window can trigger a "
                   "<strong>penalty period</strong> &mdash; a stretch of time "
                   "Medicaid will not pay toward long-term care. Not every transfer "
                   "counts: HFS says a transfer to a spouse, or a small gift "
                   "consistent with your parent&rsquo;s past giving, will not "
                   "trigger one."),
        "sources": srcs("hfs_ltc_brochure", "hfs_ltc_clients"),
        "body": [
            ("The 60-month look-back, and what it looks back at", [
                "<p>Illinois HFS's own brochure for long-term care applicants, "
                "&ldquo;Nursing Home Services &amp; Information for Couples&rdquo; "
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
                "<p>HFS states plainly: transferring resources for less than their "
                "value &ldquo;may lead to a period of time Illinois will not help "
                "pay for your care,&rdquo; for the same three services as above. "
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
                "<li><strong>Transfers to a spouse.</strong> HFS states your "
                "parent &ldquo;may transfer property to your spouse, or to "
                "someone else for your spouse's sole benefit,&rdquo; and that a "
                "spouse may also keep the home, a car, and household "
                "furnishings.</li>"
                "<li><strong>Returning the property.</strong> HFS states a "
                "penalty can be eliminated by getting the transferred property "
                "back.</li></ul>",
                "<p>This guide is not going to put a current dollar ceiling on "
                "the spousal exception &mdash; see below for why.</p>",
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
                "penalty is still running, HFS states the new penalty &ldquo;starts "
                "the month after the previous one ends&rdquo; rather than running "
                "at the same time. HFS also states your parent &ldquo;remain[s] "
                "eligible for other medical services&rdquo; during a penalty "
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
                "to 2015, and the brochure says the spousal limit &ldquo;may "
                "increase yearly.&rdquo; Eleven years on, this guide has no way "
                "to confirm those 2015 numbers still apply, so it will not repeat "
                "them. For the amount a spouse at home can currently keep, see "
                "the Community Spouse Resource Allowance and Community Spouse "
                "Maintenance Needs Allowance figures in "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care</a>, which this library "
                "verified against HFS's current 2026 notice &mdash; that is a "
                "related but legally separate rule from the transfer exception "
                "on this page, so ask the FCRC which one applies to a specific "
                "transfer.</p>",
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
        "slug": "illinois-assisted-living-involuntary-move-out",
        "bridge": ("Knowing the notice and appeal process is a different question "
               "from knowing whether your parent actually needs a higher level of "
               "care than this community can give."),
        "reviewed": "2026-11-23",
        "title": "Can an Illinois Assisted Living Make Your Parent Move Out?",
        "h1": "Can an Illinois assisted living make your parent move out, and how much notice must it give?",
        "desc": ("Illinois Department of Public Health's own form requires 30 "
                 "days' written notice and a right to appeal before an assisted "
                 "living establishment can end a resident's stay. The process, "
                 "read off the state's own paperwork."),
        "intent": "worry / resident rights",
        "answer": ("<strong>Only through a formal process &mdash; not simply by "
                   "being asked to leave.</strong> The Illinois Department of "
                   "Public Health's own Involuntary Termination of Residency form "
                   "states that a <strong>30-day prior written notice</strong> "
                   "must go to the resident, the resident&rsquo;s representative, "
                   "or both, and to the long-term care ombudsman, and that a "
                   "resident who appeals the termination &ldquo;has the right to "
                   "continue to reside in the "
                   "establishment until a decision is rendered.&rdquo; The Illinois "
                   "Department on Aging&rsquo;s residents&rsquo; rights brochure, "
                   "which it says is &ldquo;appropriate for nursing homes and "
                   "assisted living&rdquo;, lists four reasons a facility can make "
                   "a resident leave &mdash; see below."),
        "sources": srcs("idph_al_itr_form", "idoa_ltc_rights_page", "idoa_resident_rights_brochure", "idph_al_div", "idoa_ombudsman", "idoa_ombudsman_contact"),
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
        "title": "Should You Sign a Nursing Home Admission Agreement as &ldquo;Responsible Party&rdquo;?",
        "h1": "Should I sign my parent's nursing home admission contract as the responsible party?",
        "desc": ("Federal law bars a Medicare- or Medicaid-certified nursing "
                 "home from making you personally pay your parent's bill. Here "
                 "is what &ldquo;responsible party&rdquo; language can and cannot "
                 "legally ask of you, read off CMS's own current guidance."),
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
        "slug": "medicare-fast-appeal-hospital-rehab-discharge",
        "bridge": ("Winning a few more covered days is a different question from "
               "knowing what level of care your parent will need once those days "
               "run out."),
        "reviewed": "2026-11-23",
        "title": "Discharged Too Soon? How a Medicare Fast Appeal Works",
        "h1": "My parent is being discharged from the hospital or from rehab too soon. Can we appeal?",
        "desc": ("Medicare gives patients leaving a hospital or a skilled nursing "
                 "(rehab) stay the right to a fast appeal. The two notices, the "
                 "deadlines and who pays while you wait, read off Medicare.gov."),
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
        "sources": srcs("medicare_fast_appeals", "medicare_discharge_checklist"),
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
                "for that. See "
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
        "slug": "illinois-medicaid-pending-nursing-home",
        "bridge": ("Getting the application decided is a different question from "
                   "knowing whether a nursing home is the right level of care for "
                   "your parent in the first place."),
        "reviewed": "2026-11-27",
        "title": "Medicaid Pending in an Illinois Nursing Home: Who Pays, How Long",
        "h1": "My parent is in an Illinois nursing home and Medicaid is still pending. What happens now?",
        "desc": ("How long Illinois has to decide a long-term care Medicaid "
                 "application, what Provisional Eligibility is, what your parent "
                 "may owe meanwhile and what the nursing home cannot do, read off "
                 "HFS, the Auditor General and the Department on Aging."),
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
        "slug": "illinois-parent-refuses-to-move-guardianship",
        "bridge": ("Whether the law lets you decide for your parent is a separate "
                   "question from what level of care your parent actually needs."),
        "reviewed": "2026-11-24",
        "title": "Parent Refuses to Move? Illinois Options and Guardianship",
        "h1": "My parent isn't safe at home but refuses to move. What can we do in Illinois?",
        "desc": ("Illinois presumes an adult can make their own decisions. What "
                 "the state's Guardianship and Advocacy Commission says to try "
                 "first, when guardianship applies, and how the court process "
                 "works, read off its own pages."),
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
        "slug": "long-term-care-insurance-assisted-living-illinois",
        "bridge": ("Whether a policy will pay is a separate question from which "
                   "level of care your parent actually needs now."),
        "reviewed": "2026-11-25",
        "title": "Long-Term Care Insurance and Assisted Living in Illinois",
        "h1": "My parent has long-term care insurance. Will it pay for assisted living?",
        "desc": ("Benefit triggers, the elimination period, facility rules and "
                 "what to do if a claim stalls, read off the Illinois Department "
                 "of Insurance and the guide the state posts."),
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
        "reviewed": "2026-11-26",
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
        "sources": srcs("idph_alz_plan", "idph_al_div"),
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
                 "duties, and what happens without one."),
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
        "slug": "dementia-evaluation-parent-illinois",
        "bridge": ("Finding out what is behind the changes in your parent is a "
                   "different question from knowing what kind of help or setting "
                   "they need now."),
        "reviewed": "2026-11-29",
        "title": "Getting a Parent Evaluated for Dementia in Illinois",
        "h1": "How do we get our parent evaluated for dementia near Evanston?",
        "desc": ("The Medicare visits that check memory and what they cost, why "
                 "Illinois says to see a provider first, and the state&rsquo;s "
                 "regional Alzheimer&rsquo;s centres that serve Cook County."),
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
                        "idph_alz_programs", "idph_alz_plan"),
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
        "desc": ("Medicare.gov lists adult day care as long-term care it "
                 "doesn&rsquo;t cover. What Illinois&rsquo; Community Care Program "
                 "and the VA&rsquo;s Adult Day Health Care pay for instead, and an "
                 "Evanston program to start with."),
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
        "desc": ("Questions to ask about an Illinois assisted living quote and "
                 "contract before a family signs: services, care levels, other "
                 "charges, rate changes and who signs, from state sources."),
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
                        "idoa_ombudsman", "medicare_ltc_cov"),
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
                "community fee, and is any part of it refundable?</li>"
                "<li><strong>A second person.</strong> If two people share the "
                "apartment, what does the second person pay?</li>"
                "<li><strong>The written care plan.</strong> When will it be written, "
                "and do the services in it match the services in the quote?</li>"
                "<li><strong>The bill.</strong> Will each statement be itemised, so "
                "you can match every charge to a line of the contract?</li>"
                "</ul>",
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
                "</ul>",
                "<p>This page does not state a notice period for rate increases. "
                "The rules are in the Assisted Living and Shared Housing Act and Part "
                "295, which IDPH&rsquo;s Assisted Living page links to, and this "
                "guide could not open those texts on the state legislature&rsquo;s "
                "site on the day it was written. The Long-Term Care Ombudsman "
                "Program, below, can tell you what applies.</p>",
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
                "you sign as the responsible party?</a></p>",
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
                 "VA Aid and Attendance, and insurance, with official sources."),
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
        "slug": "illinois-hire-family-member-caregiver",
        "bridge": ("Knowing a relative can be the paid aide is a different question "
                   "from knowing whether your parent will qualify for the programme "
                   "that pays for one."),
        "reviewed": "2026-12-01",
        "title": "Can a Family Member Get Paid to Care for My Parent in Illinois?",
        "h1": "Can a family member get paid to care for my parent in Illinois?",
        "desc": ("Illinois&rsquo;s Community Care Program lets some in-home service "
                 "providers hire a family member, including a spouse, as a paid "
                 "Home Care Aide. What the state requires, and how to ask."),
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
        "slug": "assisted-living-money-runs-out-illinois",
        "bridge": ("Knowing what happens when the money runs out is a different "
                   "question from knowing which level of care your parent needs "
                   "now."),
        "reviewed": "2026-12-02",
        "title": "What Happens When a Parent's Money Runs Out in Illinois Assisted Living?",
        "h1": "What happens when your parent&rsquo;s money runs out in an Illinois assisted living?",
        "desc": ("Medicare does not pay for assisted living. What Illinois offers "
                 "instead (the Medicaid Supportive Living Program and nursing home "
                 "Medicaid), the notice rules, and what to ask before you sign."),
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
        "slug": "incontinence-supplies-medicare-medicaid-illinois",
        "bridge": ("Finding out who pays for the supplies is a separate question "
                   "from whether the help your parent has at home is still "
                   "enough."),
        "reviewed": "2026-12-03",
        "title": "Does Medicare or Illinois Medicaid Pay for Incontinence Supplies?",
        "h1": "Does Medicare or Illinois Medicaid pay for your parent&rsquo;s incontinence supplies?",
        "desc": ("Original Medicare does not pay for adult briefs or pads. What "
                 "Medicare Part B does cover, what Illinois Medicaid pays for, and "
                 "the federal tax rule on the cost."),
        "intent": "who pays for incontinence supplies for an elderly parent in Illinois",
        "answer": ("<strong>Original Medicare does not pay for them.</strong> "
                   "Medicare.gov says: &ldquo;You pay 100% for non-covered items and "
                   "services, including incontinence supplies and adult "
                   "diapers.&rdquo; Some Medicare Advantage Plans offer extra "
                   "benefits Original Medicare does not, so a parent in one should "
                   "ask the plan. Illinois Medicaid is different: the state&rsquo;s "
                   "Medical Programs pay for &ldquo;Medical equipment &amp; "
                   "supplies&rdquo;, and HFS&rsquo;s handbook for medical supply "
                   "providers names incontinence supplies among the supplies they "
                   "send each month. Under that handbook, which covers traditional "
                   "(fee-for-service) Medicaid, a current practitioner&rsquo;s order "
                   "is part of the record a supplier must keep; a parent in a "
                   "Medicaid managed care plan should ask the plan what it needs."),
        "sources": srcs("medicare_incontinence", "medicare_supplies",
                        "medicare_prosthetics", "hfs_591", "hfs_m200", "irs_p502"),
        "body": [
            ("What Original Medicare pays, and what it does not", [
                "<p>Medicare.gov&rsquo;s page on incontinence supplies and adult "
                "diapers marks them &ldquo;Not Covered&rdquo; and says: "
                "&ldquo;You pay 100% for non-covered items and services, including "
                "incontinence supplies and adult diapers.&rdquo; Its page on "
                "supplies says the same of everyday items: Part B &ldquo;usually "
                "doesn&rsquo;t cover common medical supplies that you typically use "
                "at home, like bandages and gauze&rdquo;.</p>",
                "<p>One related item is covered. Medicare.gov&rsquo;s page on "
                "prosthetic devices says Part B &ldquo;covers prosthetic devices when "
                "a doctor or other health care provider orders them&rdquo;, and its "
                "list of examples includes &ldquo;Urological supplies.&rdquo; After "
                "the Part B deductible, you pay 20% of the Medicare-approved amount, "
                "and Medicare will only pay for a prosthetic device from a supplier "
                "that participates in Medicare. That page does not list which "
                "urological supplies are included, so ask the doctor who orders "
                "them and the supplier before you buy.</p>",
                "<p>For equipment such as a walker or a hospital bed, see "
                '<a href="/guides/medicare-durable-medical-equipment-coverage/">Does '
                "Medicare pay for a wheelchair, walker or hospital bed at home?</a></p>",
            ]),
            ("If your parent has a Medicare Advantage Plan", [
                "<p>The rule above is for Original Medicare. Medicare.gov&rsquo;s "
                "incontinence page adds that some Medicare Advantage Plans (Part C) "
                "&ldquo;offer extra benefits that Original Medicare doesn&rsquo;t "
                "cover&rdquo;, and says to contact the plan for more information. "
                "It does not say which plans include incontinence supplies, so "
                "call the number on your parent&rsquo;s plan card and ask, before "
                "you buy another month&rsquo;s supply. Free help "
                "comparing plans is described in "
                '<a href="/guides/illinois-senior-health-insurance-program/">who '
                "can help your parent choose a Medicare plan for free</a>.</p>",
            ]),
            ("What Illinois Medicaid pays for", [
                "<p>The Illinois Department of Healthcare and Family Services "
                "(HFS) lists the services its Medical Programs pay for in its "
                "brochure HFS 591. The list includes &ldquo;Medical equipment &amp; "
                "supplies&rdquo;. HFS&rsquo;s handbook for providers of medical "
                "equipment and supplies (Chapter M-200, issued September 2015) "
                "says: &ldquo;Providers who dispense equipment or supplies, such as "
                "incontinence supplies, on a monthly basis must confirm orders each "
                "month prior to dispensing.&rdquo; It says confirmation by a live "
                "caller is not required, and: &ldquo;Orders not confirmed should not "
                "be dispensed. Confirmations must be made no more than 14 calendar "
                "days prior to the scheduled shipment day of the equipment or supply "
                "items.&rdquo; So expect the supplier to confirm each month&rsquo;s "
                "order before it ships.</p>",
                "<p>For a parent in traditional (fee-for-service) Illinois Medicaid, "
                "not a managed care plan, the same handbook sets the ground rules a "
                "supplier works to. "
                "The record it must keep includes the &ldquo;Current "
                "practitioner&rsquo;s order&rdquo;. On amounts, it says: "
                "&ldquo;the quantity of medical supplies will be limited to the "
                "amount indicated by the ordering practitioner or to a reasonable "
                "quantity for a month, whichever is less.&rdquo; It adds that for "
                "many items HFS has set maximum quantities, listed on its DME Fee "
                "Schedule, and that quantities over those maximums need prior "
                "approval from HFS; for a parent in a managed care plan, the "
                "handbook says prior approval requests go to the plan.</p>",
                "<p>If the doctor orders more than HFS&rsquo;s maximum, the "
                "handbook says the supplier must ask HFS to approve the whole "
                "order. It may not hand over only the maximum, or hand over the "
                "full amount and bill the patient for the extra, unless the doctor "
                "confirms the extra is not medically necessary, HFS turns down the "
                "request because the extra is not medically necessary, or the items "
                "are for the patient&rsquo;s convenience. The handbook says: "
                "&ldquo;Only in instances where the supplying provider can clearly "
                "document that items are being dispensed solely for patient "
                "convenience can the patient be charged. In such instances, the "
                "provider must inform the patient of his or her financial liability "
                "before dispensing the items.&rdquo; The handbook does not name the "
                "products or the monthly numbers for incontinence supplies, so this "
                "guide does not either; a medical supplier enrolled with HFS can "
                "tell you.</p>",
                "<p>If your parent&rsquo;s Illinois Medicaid is through a managed "
                "care health plan, the handbook says the plan, not HFS, handles prior "
                "approval and payment: &ldquo;If the participant transitions to an "
                "MCO or MCCN, that contract entity is the source of submission of "
                "any prior approval requests and/or reimbursement of the items or "
                "service.&rdquo; In that case, call the plan&rsquo;s member "
                "services number and ask which suppliers it uses. How Illinois "
                "Medicaid eligibility works for an older parent is in "
                '<a href="/guides/illinois-medicaid-long-term-care/">how Illinois '
                "Medicaid pays for long-term care</a>.</p>",
            ]),
            ("If your parent lives in a nursing home or Supportive Living", [
                "<p>For nursing home residents whose Illinois Medicaid is billed to "
                "HFS directly (traditional fee-for-service, not a managed care "
                "plan), the handbook says: &ldquo;Long term care (LTC) facilities "
                "have an HFS reimbursement process in place to cover routine medical "
                "or personal care supplies&rdquo;, paid through the facility&rsquo;s "
                "daily rate, and that HFS will consider prior approval only for "
                "items that are not routine. It also says: &ldquo;Long Term Care "
                "(LTC) facilities are required to provide medical equipment, devices "
                "and supplies commonly used in patient care as a part of the per "
                "diem reimbursement paid to the facilities by the department.&rdquo; "
                "The handbook says the supplies included in the facility&rsquo;s "
                "daily rate are listed in its Appendix M-6 and in HFS&rsquo;s DME "
                "Fee Schedule; neither list is in the handbook file read for this "
                "guide, so ask the facility how it supplies them and whether "
                "anything is charged to the resident. For a resident in a Medicaid "
                "managed care plan, the handbook says prior approval requests go to "
                "the plan, so ask the plan and the facility.</p>",
                "<p>Supportive Living is treated differently. The handbook says: "
                "&ldquo;These LTC limitations do not apply to residents of "
                "Supportive Living (SLF) facilities. A SLF resident is considered to "
                "be residing in his or her own home for purposes of determining "
                "coverage for medical equipment and supplies.&rdquo; How the Supportive "
                "Living Program works is in "
                '<a href="/guides/illinois-supportive-living-program/">the '
                "Supportive Living Program, explained</a>.</p>",
            ]),
            ("If you pay for them yourself: the federal tax rule", [
                "<p>For 2025 federal returns, IRS Publication 502 says: &ldquo;You "
                "can&rsquo;t include in medical expenses the amount you pay for "
                "diapers or diaper services, unless they are needed to relieve the "
                "effects of a particular disease.&rdquo; Whether the cost can be "
                "counted, and who can claim a parent&rsquo;s medical expenses, are "
                "explained in "
                '<a href="/guides/assisted-living-tax-deduction-parent/">Can we '
                "deduct our parent&rsquo;s assisted living or memory care "
                "costs?</a> This is the published rule, not tax advice.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>The pages read for this guide do not list which incontinence "
                "products Illinois Medicaid pays for, how many a month, or which "
                "suppliers near Evanston are enrolled with HFS. HFS&rsquo;s "
                "handbook is written for suppliers and dates from 2015, with some "
                "sections revised since; the supplier or your parent&rsquo;s plan "
                "has the current limits. Ask your parent&rsquo;s doctor whether "
                "anything should be checked first: Medicare.gov&rsquo;s pages "
                "read here say who pays, not what causes incontinence or how it "
                "is treated.</p>",
            ]),
        ],
    },

    {
        "slug": "selling-parents-house-illinois-medicaid",
        "bridge": ("Working out what happens to the house is a separate problem "
                   "from working out whether assisted living or memory care is "
                   "actually the right level of care for your parent."),
        "reviewed": "2026-12-03",
        "title": "Selling Your Parent's House to Pay for Care in Illinois Medicaid",
        "h1": "Should we sell our parent&rsquo;s house before or after a move, and what does it do to Illinois Medicaid?",
        "desc": ("Illinois HFS rules treat a parent&rsquo;s home very differently "
                 "while it is lived in, while it is listed for sale, and after it "
                 "is actually sold. What the state&rsquo;s own rule text says about "
                 "each stage, and what this guide could not confirm."),
        "intent": "worry / paying for care",
        "answer": ("<strong>It depends on whether anyone still lives there and "
                   "whether the home has actually sold.</strong> Illinois HFS's "
                   "own administrative rule treats your parent&rsquo;s home as an "
                   "<strong>exempt resource</strong> &mdash; not counted toward "
                   "Medicaid&rsquo;s asset limit &mdash; for as long as your parent "
                   "lives there, or has left it for a nursing home while a spouse "
                   "or dependent relative stays behind. A home that is no longer "
                   "exempt is still not counted for at least six months while it "
                   "is listed for sale and your parent keeps making a good-faith "
                   "effort to sell it; after six months HFS reviews whether to "
                   "extend that. Once your parent moves out for good with no spouse or "
                   "dependent relative remaining, or once the home actually "
                   "<strong>sells</strong>, that protection changes: the equity, or "
                   "the cash in hand, becomes a resource HFS counts toward "
                   "eligibility. None of the state pages this guide read "
                   "states a grace period for "
                   "reinvesting sale proceeds into another home &mdash; see "
                   "below."),
        "sources": srcs("hfs_exempt_resources_rule", "hfs_resources_rule",
                        "hfs_ltc_factors_rule", "idoa_medicaid_limits_2026",
                        "hfs_ltc_brochure", "hfs_estate_liens"),
        "body": [
            ("While your parent lives there, the home is exempt", [
                "<p>Illinois HFS's administrative rule on exempt resources (89 Ill. "
                "Adm. Code 120.381) states that &ldquo;homestead property&rdquo; "
                "&mdash; the home and the land it sits on &mdash; is exempt from "
                "Medicaid's asset test as long as it is the person's "
                "&ldquo;principal place of residence.&rdquo; That exemption does "
                "not disappear the day your parent moves into a nursing home. The "
                "rule states: &ldquo;If a person leaves his or her home to live in "
                "a long term care facility, the property is considered exempt, "
                "irrespective of the person's intent to return, as long as a "
                "spouse or dependent relative of the eligible person continues to "
                "live there.&rdquo;</p>",
                "<p>What ends the exemption is moving out <em>without</em> a "
                "spouse or dependent relative staying behind, and without intent "
                "to return. HFS's rule is specific about the date this takes "
                "effect: &ldquo;If a person (and spouse, if any) moves out of his "
                "or her home without the intent to return, the home is no longer "
                "exempt because it is no longer the person's principal place of "
                "residence&hellip; The person's equity in the former home is "
                "treated as an available resource effective with the first day of "
                "the month following the month it is no longer his or her "
                "principal place of residence.&rdquo; In plain terms: the clock "
                "does not start on moving day itself, but it does start the very "
                "next month.</p>",
                "<p>A note on the rule text quoted on this page: the copies of 89 "
                "Ill. Adm. Code 120.380, 120.381 and 120.385 that HFS publishes on "
                "its own website are emergency amendments, which each copy dates "
                "as &ldquo;effective July 1, 2012 through June 30, 2013&rdquo;. "
                "This guide quotes those HFS copies. Before relying on any detail "
                "of them, ask the Family Community Resource Center (FCRC) "
                "caseworker handling the application how the rule reads "
                "today.</p>",
            ]),
            ("A home equity limit applies too &mdash; but it has exceptions", [
                "<p>Separately from whether the home is exempt as a residence, "
                "HFS's rule on long-term-care eligibility (89 Ill. Adm. Code "
                "120.385) caps how much home equity a person can have and still "
                "be eligible for long term care services. HFS's 2012-13 "
                "emergency copy of that rule ties the cap to the minimum home "
                "equity figure under federal law, raised every year by the "
                "Consumer Price Index and rounded to the nearest $1000; this "
                "guide does not quote that copy's wording as the rule in force "
                "today. The Illinois Department on Aging's own 2026 "
                "Medicaid income and resource standards sheet lists that figure "
                "for 2026 as a <strong>Home Equity Limit of $752,000</strong>. "
                "Like the spousal allowance figures elsewhere on this site, this "
                "is reissued every year &mdash; do not carry it past 2026; ask "
                "the FCRC handling the "
                "application for the current year's figure.</p>",
                "<p>HFS's rule also states the equity limit does not apply at "
                "all &mdash; whatever the home is worth &mdash; when certain "
                "people are &ldquo;lawfully residing in the person's home&rdquo;: "
                "&ldquo;the person's spouse&rdquo;; &ldquo;the person's child "
                "who is under age 21&rdquo;; or &ldquo;the person's adult child "
                "who is blind&rdquo; or &ldquo;disabled&rdquo; (as the rule "
                "defines those terms). Where none of those apply and the equity limit "
                "would otherwise cut off eligibility, the same rule allows a "
                "person to &ldquo;request a hardship waiver,&rdquo; and lists "
                "what HFS considers: how long the person owned and lived in the "
                "home, whether a local property boom inflated its value after "
                "they bought it, whether the home is a substantial share of the "
                "person's total assets, and &ldquo;whether the person intends to "
                "return to the home after a period of institutionalization or, "
                "if the person does not intend to return, whether the home can "
                "be sold after being listed for sale or, if it cannot be sold, "
                "can produce income commensurate with similar income producing "
                "properties in the geographic area.&rdquo;</p>",
            ]),
            ("If the home is listed for sale but has not sold yet", [
                "<p>This is the detail that matters most for the "
                "<em>should we sell before or after the move?</em> question. "
                "Once a home stops being exempt as a residence, HFS's rule on "
                "resources (89 Ill. Adm. Code 120.380) does not automatically "
                "count it as an available asset if it is genuinely for sale: "
                "&ldquo;the property has been listed for sale, in which case the "
                "property will not be counted as available for at least six "
                "months as long as the person continues to make a good faith "
                "effort to sell the property.&rdquo; HFS says that effort can be "
                "shown with &ldquo;advertisements or documentation of the "
                "listing of the property with licensed real estate agents or "
                "brokers that includes a report of any offer from prospective "
                "buyers.&rdquo;</p>",
                "<p>If six months pass without a sale, HFS does not simply end "
                "the protection. The rule states the Department will review the "
                "case and consider extending it based on factors including "
                "whether &ldquo;the asking price is less than the fair market "
                "value of the property,&rdquo; whether a &ldquo;qualified "
                "realtor&rdquo; is marketing it in good faith, whether there is "
                "a thin market for that type of property, and whether the "
                "person has &ldquo;rejected any reasonable offer to buy the "
                "property.&rdquo; A family that prices realistically and keeps "
                "paperwork from the listing agent is in a stronger position than "
                "one that cannot show the effort.</p>",
                "<p>Renting the house out instead of selling it is treated "
                "differently again. The same rule says a former home that is no "
                "longer exempt is not counted as available if it &ldquo;is "
                "producing annual net income for the person in an amount that is "
                "not less than six percent of the person's equity value in the "
                "property,&rdquo; with net income worked out after the business "
                "expenses allowed for federal income tax purposes.</p>",
            ]),
            ("Once the home actually sells", [
                "<p>HFS's resources rule defines a &ldquo;resource&rdquo; as "
                "&ldquo;cash or any other personal or real property that a "
                "person owns and has the right, authority or power to "
                "liquidate.&rdquo; A house is one kind of property; the money it "
                "sells for is another, and the rule's home exemption is written "
                "for the <em>home</em>, not for sale proceeds sitting in a bank "
                "account. Once the sale closes, your parent holds cash &mdash; a "
                "resource like any other &mdash; and HFS counts it against the "
                "same asset limit as any other money they own.</p>",
                "<p>For a single applicant for AABD Medical (AABD is Aid to the "
                "Aged, Blind or Disabled), the Department on Aging's 2026 "
                "standards sheet lists the resource limit as "
                "<strong>$17,500</strong>. "
                "Sale proceeds that push total non-exempt resources above that "
                "figure do not necessarily end eligibility outright &mdash; "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care, and what spend-down "
                "means</a> covers spenddown, which exists for exactly this kind "
                "of situation &mdash; but the caseworker, not this guide, works "
                "out what counts and what a spenddown obligation would be once "
                "that cash is in hand.</p>",
                "<p>If your parent is applying for long-term care while a husband "
                "or wife still lives in the community, HFS's resources rule "
                "counts the couple's money together: &ldquo;all nonexempt "
                "resources owned by the institutionalized spouse, the community "
                "spouse, or both shall be considered available to the "
                "institutionalized spouse&rdquo;, and &ldquo;From the total "
                "amount of such resources may be deducted a Community Spouse "
                "Resource Allowance&rdquo;. The Department on Aging's 2026 "
                "standards sheet lists the Spousal Impoverishment Resource "
                "Allowance for 2026 as <strong>$162,660</strong>. That is a "
                "published figure, not the amount a particular spouse keeps: "
                "HFS's long-term care brochure says the FCRC caseworker "
                "&ldquo;will tell you the actual amount you may give to your "
                "spouse.&rdquo;</p>",
            ]),
            ("Giving the house away, or selling it for less than it is worth", [
                "<p>Selling at a fair price and selling cheaply to keep more in "
                "the family are treated very differently. HFS's own long-term "
                "care brochure states that transfers for less than fair value "
                "made &ldquo;within 60 months (5 years) of the date you apply for "
                "medical coverage and are living in a nursing home, SLF or you "
                "apply for or receive in-home care services through DoA&rdquo; "
                "can trigger a penalty period during which the state will not "
                "pay for care in a nursing home, a supportive living facility or "
                "home and community-based services; other medical coverage "
                "continues if your parent is eligible &mdash; the same "
                "look-back rule covered in full in "
                '<a href="/guides/illinois-medicaid-look-back-period/">Illinois '
                "Medicaid&rsquo;s five-year look-back period and transfer "
                "penalties, explained</a>. Selling the house to a family member "
                "for well under its market value, even with good intentions, is "
                "a transfer for less than fair value under this rule, exactly "
                "like a cash gift would be.</p>",
                "<p>If the house has already been given away or sold cheaply, "
                "the same brochure says: &ldquo;You may eliminate a penalty by "
                "getting back the property that was transferred or you can apply "
                "for a hardship if it can be proven that the penalty would cause "
                "you to be without food, shelter, clothing or necessary medical "
                "care.&rdquo;</p>",
            ]),
            ("If HFS has already filed a lien on the house", [
                "<p>A lien is a separate issue from the resource rules above, "
                "and it can exist at the same time your parent still owns and "
                "lives in the home. HFS's own estate recovery page says that "
                "from June 2, 2022, &ldquo;Public Act 102-1037 restricts the "
                "filing of new liens on real property as a means of collection "
                "in these cases&rdquo;; &ldquo;Liens filed prior to the effective "
                "date will still be pursued.&rdquo; For a lien filed before "
                "then, the page lists two situations: &ldquo;If you receive AABD, "
                "MAG and/or MANG cash and medical assistance during your "
                "lifetime, a lien will be filed in the amount of the cash "
                "assistance that was received&rdquo;, and, for someone on AABD "
                "medical assistance only who lived in a long-term care facility "
                "and had been in a medical institution for at least 120 "
                "consecutive days, &ldquo;a lien will be filed in the amount of "
                "all medical assistance received, both before and during the "
                "time&rdquo; in a long-term care facility. For a lien filed "
                "because your parent was in a medical institution, the page says "
                "&ldquo;The lien will be released if you are discharged from the "
                "medical institution to return to your home.&rdquo; It also says "
                "&ldquo;A lien will not be filed against your real property when "
                "you reside in a long-term care facility if your property is "
                "occupied by your spouse, your child under age 21, your child "
                "over age 21 who is blind or disabled or, in some cases your "
                "siblings.&rdquo; The same page is explicit that a lien does "
                "not force a sale: &ldquo;No action will be taken to force the "
                "sale of your property&rdquo; while your parent is alive, but "
                "&ldquo;if and when the property is sold, the lien will be paid "
                "from the sale proceeds.&rdquo;</p>",
            ]),
            ("What this guide could not verify", [
                "<p>Some state Medicaid programs give a family a window to put "
                "sale proceeds into a new, smaller home and keep that money "
                "exempt. None of the pages this guide read &mdash; HFS's copies "
                "of the three rule sections quoted above, HFS's long-term care "
                "brochure (HFS 3191), HFS's estate recovery page and the "
                "Department on Aging's 2026 standards sheet &mdash; states "
                "whether Illinois offers a reinvestment "
                "window like that, or how long it would last. Rather than guess, "
                "this guide leaves that question open: ask the FCRC caseworker "
                "handling the application before assuming the proceeds can be "
                "protected by buying another home.</p>",
                "<p>This guide also could not find an HFS page stating, in plain "
                "language, how a sale is supposed to be reported mid-application "
                "or mid-eligibility, or within how many days. That is a process "
                "question for the FCRC, not something this guide will invent an "
                "answer to.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This page covers only how a home and its sale proceeds are "
                "treated as a resource. It does not cover what happens to the "
                "house after your parent dies &mdash; see "
                '<a href="/guides/illinois-medicaid-estate-recovery/">Will '
                "Illinois take my parent's house after Medicaid pays for "
                "care?</a> for that separate question &mdash; and it does not "
                "cover whether your parent needs assisted living, memory care or "
                "skilled nursing in the first place.</p>",
                "<p>If you are not yet sure which level of care applies, the "
                '<a href="/">free six-question assessment</a> on this site walks '
                "through that question and shows its reasoning. It asks for no "
                "name, no email and no phone number, and your answers never "
                "leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "call-medicare-for-parent-authorization",
        "bridge": ("Getting Medicare to talk to you is a different question from "
                   "knowing what kind of care your parent now needs."),
        "reviewed": "2026-12-03",
        "title": "Can I Call Medicare for My Parent? Permission and the CMS-10106 Form",
        "h1": "Can I call Medicare for my parent? How a family member gets permission",
        "desc": ("1-800-MEDICARE talks to you about a parent only with their verbal "
                 "permission on the call or a signed authorization. How each works."),
        "intent": "can I call Medicare on behalf of my parent authorization form CMS-10106",
        "answer": ("<strong>Only with your parent&rsquo;s permission.</strong> "
                   "Medicare&rsquo;s fact sheet for family members says: &ldquo;Medicare "
                   "can only give you personal health information about your friend or "
                   "family member if they give verbal permission while you&rsquo;re on the "
                   "phone with Medicare or if they&rsquo;ve added you as an authorized "
                   "representative.&rdquo; Your parent adds you with the form "
                   "&ldquo;Authorization to Disclose Personal Health Information&rdquo; "
                   "(CMS-10106). Done online in your parent&rsquo;s Medicare.gov account, "
                   "you can call for them straight away; on paper by post, the fact sheet "
                   "says you will generally need to wait a few weeks."),
        "sources": srcs("medicare_11441", "cms_10106", "medicare_talk"),
        "body": [
            ("The quickest way: your parent on the call", [
                "<p>If your parent can join the call, they can give "
                "1-800-MEDICARE permission out loud to talk to you. The fact sheet "
                "says 1-800-MEDICARE (1-800-633-4227) gives Medicare information 24 "
                "hours a day, including weekends, and to have your parent&rsquo;s "
                "Medicare card ready when you call. TTY users can call "
                "1-877-486-2048. Medicare.gov&rsquo;s Talk to someone page says you "
                "can talk or live chat with a real person &ldquo;24 hours a day, 7 "
                "days a week (except some federal holidays.)&rdquo;</p>",
            ]),
            ("For ongoing help: the authorization form", [
                "<p>The form says: &ldquo;By law, you must give 1-800-MEDICARE "
                "permission in writing before 1-800-MEDICARE can share any information "
                "with someone other than you.&rdquo; On it your parent names up to two "
                "people or organizations (more can be listed on the back), chooses "
                "&ldquo;Any information&rdquo; or limited information (such as "
                "Medicare eligibility, claims, health and drug plan enrollment, or "
                "premium payments), and chooses whether the permission lasts "
                "indefinitely or only between a start and an end date. The form adds "
                "that your state may have different limits on how long Medicare can "
                "share the information.</p>",
                "<p>There are two ways to send it. Online: the form says to log in to "
                "your parent&rsquo;s secure Medicare.gov account &ldquo;For faster "
                "service&rdquo;, and the fact sheet says that if you choose this "
                "option, &ldquo;you can immediately call and talk on behalf of your "
                "friend or family member.&rdquo; By post: the signed form goes to "
                "1-800-MEDICARE Written Authorization Dept., PO Box 1270, Lawrence, KS "
                "66044, and the fact sheet says you will generally need to wait a few "
                "weeks before you can call for your parent. You can also call "
                "1-800-MEDICARE for help with the form; the fact sheet says the "
                "representative will then mail the completed form to your parent to "
                "sign and return.</p>",
                "<p>Your parent can cancel the permission at any time by writing to "
                "the same address, the form says; information already released under "
                "it is not taken back.</p>",
                "<p>After a parent has died, the same form can be used to get their "
                "information if you have the legal right to it, for example as "
                "executor; the form says to include a copy of the legal "
                "documentation that gives you that authority.</p>",
            ]),
            ("What the permission does not do", [
                "<p>The form gives permission to 1-800-MEDICARE to share your "
                "parent&rsquo;s information with you. Logging in to your parent&rsquo;s "
                "Medicare.gov account is separate: the fact sheet says your parent "
                "must give you permission to log into it, and describes how to add a "
                "representative under &ldquo;My representatives&rdquo; in the account "
                "settings. Talking to your parent&rsquo;s doctor is separate again: "
                "the fact sheet says the doctor must get your parent&rsquo;s permission "
                "to talk to you about their care.</p>",
                "<p>Both Medicare sources used here speak only of 1-800-MEDICARE. "
                "They do not say whether a Medicare Advantage plan or a drug plan "
                "accepts this permission, so if your parent is in one, call the "
                "number on the plan card and ask what it needs.</p>",
                "<p>If someone signs the form for your parent as a personal "
                "representative, the form asks for a copy of the paperwork that shows "
                "they can act for the person, &ldquo;like a Power of Attorney&rdquo;. "
                "Making health care decisions for a parent is a different matter, set "
                "by Illinois law: see "
                '<a href="/guides/illinois-advance-directive-power-of-attorney/">Does '
                "my parent need a power of attorney for health care in Illinois?</a> "
                "and, for money, "
                '<a href="/guides/illinois-power-of-attorney-for-property/">the '
                "power of attorney for property</a>.</p>",
            ]),
            ("Free help choosing or checking a plan", [
                "<p>Medicare.gov&rsquo;s Talk to someone page lists the State Health "
                "Insurance Assistance Programs (SHIP) for free counselling on choosing "
                "a plan, reviewing coverage, costs, appeals and complaints. In "
                "Illinois that programme is described in "
                '<a href="/guides/illinois-senior-health-insurance-program/">who can '
                "help your parent choose a Medicare plan for free</a>.</p>",
                "<p>If the calls to Medicare are part of a larger change, such as a "
                "parent who needs more help at home, the "
                '<a href="/">six-question assessment</a> is a place to start.</p>',
            ]),
        ],
    },
    {
        "slug": "parent-living-alone-lonely-illinois",
        "bridge": ("Finding company and support for a parent who lives alone is a "
                   "different question from knowing what kind of care, if any, they "
                   "need now."),
        "reviewed": "2026-12-04",
        "title": "A Parent Living Alone and Lonely in Illinois: Who Helps, What It Costs",
        "h1": "My parent lives alone and is lonely: what help is there in Illinois?",
        "desc": ("After a spouse dies, a parent can be left alone. The Senior HelpLine, "
                 "Illinois Care Connections, group meals and what Medicare covers."),
        "intent": "my mom is lonely after dad died elderly parent living alone Illinois help",
        "answer": ("<strong>Start with one call to the Senior HelpLine.</strong> The "
                   "Illinois Department on Aging&rsquo;s HelpLine, 1-800-252-8966 (dial "
                   "711 for Illinois Relay), links people 60 and older and their "
                   "caregivers &ldquo;to local resources and support services in their "
                   "communities.&rdquo; It is open Monday to Friday, 8:30 a.m. to 5:00 "
                   "p.m. A parent of 60 or more who is isolated can also be referred to "
                   "Illinois Care Connections, a state programme that provides "
                   "technology and assistive devices, such as a tablet or a video "
                   "doorbell, with no income or asset test. Group meals at senior "
                   "centres and other sites are arranged through the local Area Agency "
                   "on Aging, and Medicare Part B covers a yearly depression screening."),
        "sources": srcs("idoa_helpline", "idoa_icc", "idoa_nutrition",
                        "idoa_aaa_list", "medicare_depression", "medicare_awv"),
        "body": [
            ("Who to call first", [
                "<p>The Department on Aging says its Senior HelpLine can help you "
                "&ldquo;locate services in your community, evaluate your needs and "
                "answer your questions, connect you with local care coordination "
                "services, and provide helpful information, assistance, and "
                "literature.&rdquo; You can call for your parent: the page says the "
                "team can help whether you are looking for support for yourself or a "
                "loved one. The number is 1-800-252-8966, Monday "
                "to Friday, 8:30 a.m. to 5:00 p.m.; people who are deaf or have speech "
                "impairments can dial 711 (Illinois Relay). The page suggests having "
                "your parent&rsquo;s name, age, address, the services they already "
                "receive and daytime telephone numbers to hand.</p>",
                "<p>You can also go straight to the local Area Agency on Aging. For "
                "suburban Cook County, the Department&rsquo;s list names AgeOptions, "
                "Inc., at 1-800-699-9043 (for the suburban Cook County area only) or "
                "708-383-0258; for a parent in the City of Chicago, it names the "
                "Chicago Department of Family and Support Services, 312-746-5682. The "
                "same list names the agency for every other part of Illinois. If "
                "your parent lives in another state, the HelpLine page points to the "
                "Eldercare Locator.</p>",
            ]),
            ("Tablets, video doorbells and other devices: Illinois Care Connections", [
                "<p>Illinois Care Connections (ICC) &ldquo;provides technology and "
                "assistive devices to older adults living in the community&rdquo;. "
                "It is for people aged 60 or over who live in the community. The "
                "Department says &ldquo;There are no income or asset requirements, "
                "but the older adult must have a demonstrated cognitive, functional, "
                "social, or psychological need that prevents them from functioning in "
                "the home or completing tasks that they wish to accomplish.&rdquo; It "
                "adds that &ldquo;Older adults who are socially isolated are also "
                "eligible for ICC services.&rdquo; Among those it "
                "says may benefit are people who &ldquo;Live alone and/or are "
                "physically unable to leave the house for social activities.&rdquo;</p>",
                "<p>The examples it lists include an iPad or Android tablet, a laptop, "
                "headphones, a Wi-Fi router for internet access if needed, a video "
                "doorbell, a keyless smart lock, a voice-activated home assistant, "
                "smart light bulbs and robotic pets, as well as canes, walkers, shower "
                "chairs and non-prescription vision and hearing devices. It does not "
                "provide hearing aids, prescription items, installed grab bars or "
                "shower benches, or electric scooters and wheelchairs.</p>",
                "<p>A family cannot apply directly. The referral must come from an "
                "Area Agency on Aging, a provider it funds, an adult day service, Adult "
                "Protective Services, a Care Coordination Unit or the Home Care "
                "Ombudsman; the page says &ldquo;All other provider types must refer "
                "through one of the above provider types.&rdquo; Your parent does not "
                "need to be enrolled in the Community Care Program or receiving Older "
                "Americans Act services at the time of the referral. The referral form is "
                "filled in with the older person and includes &ldquo;a three-question "
                "assessment for loneliness.&rdquo; So the practical step is to ask the "
                "Senior HelpLine or the Area Agency on Aging for an ICC referral.</p>",
            ]),
            ("Meals in company, and meals at home", [
                "<p>The Department funds group (congregate) dining through the Area "
                "Agencies on Aging. It says meals are served throughout the week at "
                "&ldquo;approximately 400 sites across the State, including senior "
                "centers, churches, senior housing buildings, community buildings, and "
                "restaurants and food trucks in certain areas.&rdquo; To join, the "
                "page says to contact your Area Agency on Aging or a nutrition provider "
                "near you. A parent who cannot get out can ask about home-delivered "
                "meals instead: see "
                '<a href="/guides/illinois-home-delivered-meals/">Can my parent get '
                "home-delivered meals in Illinois?</a> For company during the day, "
                '<a href="/guides/adult-day-care-medicare-illinois-va/">adult day '
                "programmes</a> are another option, with what Illinois and the VA "
                "pay towards them.</p>",
            ]),
            ("What Medicare covers that bears on it", [
                "<p>Medicare Part B covers a depression screening once a year; in "
                "Original Medicare, your parent pays nothing if the provider accepts "
                "assignment. Medicare.gov&rsquo;s page does not say what a Medicare "
                "Advantage plan charges, so a parent in one should ask the plan. During "
                "it, Medicare.gov says, the doctor or other provider &ldquo;will ask "
                "you questions to find out if you have depression.&rdquo; It must be "
                "done in a primary care setting, such as a doctor&rsquo;s office, where "
                "follow-up treatment or referrals are available; follow-up treatment "
                "may carry a copayment or coinsurance.</p>",
                "<p>The yearly &ldquo;Wellness&rdquo; visit, also under Part B and "
                "once every 12 months, is a conversation with the doctor to build a "
                "prevention plan, starting from a questionnaire called a &ldquo;Health "
                "Risk Assessment.&rdquo; Medicare.gov says that specific health "
                "concerns belong in a separate appointment, so that the visit stays "
                "focused on prevention. The first yearly visit cannot take place "
                "within 12 months of enrolling in Part B or of the &ldquo;Welcome to "
                "Medicare&rdquo; preventive visit. In Original Medicare your parent "
                "pays nothing for it if the provider accepts assignment, and the Part "
                "B deductible does not apply, though coinsurance or the deductible may "
                "apply to extra tests or services done at the same visit that this "
                "benefit does not cover; the page does not cover Medicare Advantage "
                "plans.</p>",
                "<p>Medicare.gov&rsquo;s depression screening page also says: "
                "&ldquo;If you or someone you know is struggling or in crisis, call or "
                "text 988, the free and confidential Suicide &amp; Crisis "
                "Lifeline.&rdquo; The page says 988 answers 24 hours a day, 7 days a "
                "week, and to call 911 in an immediate medical crisis.</p>",
            ]),
            ("Staying at home, or a move", [
                "<p>None of the programmes above asks a parent to move. If the family is also wondering "
                "whether living alone still works, two guides set out the choices "
                "without pressure: "
                '<a href="/guides/independent-living-evanston/">independent living '
                "in Evanston and the North Shore</a>, for a parent who wants company "
                "and less upkeep but needs little care, and "
                '<a href="/guides/home-care-or-assisted-living-illinois/">home care '
                "or assisted living</a>, for a parent who now needs help with daily "
                "tasks. The <a href=\"/\">six-question assessment</a> can help you see "
                "which of those questions you are really facing.</p>",
            ]),
        ],
    },
    {
        "slug": "parent-losing-sight-medicare-va-illinois",
        "bridge": ("Knowing who pays for eye care is a different question from "
                   "knowing whether your parent can still manage safely at home "
                   "as their sight fails."),
        "reviewed": "2026-12-04",
        "title": "Parent Losing Their Sight: What Medicare, the VA and Illinois Cover",
        "h1": "Our parent is losing their sight: what does Medicare pay for, and where is low-vision help near Evanston?",
        "desc": ("Macular degeneration, glaucoma or diabetic eye disease: what "
                 "Medicare Part B covers and does not, VA low-vision rehabilitation "
                 "at Hines, and Illinois help."),
        "intent": "does medicare cover low vision aids rehabilitation macular degeneration parent losing sight Illinois",
        "answer": ("<strong>Medicare Part B pays for the medical side, not for "
                   "everyday glasses or routine eye tests.</strong> Medicare.gov says "
                   "Part B covers a yearly eye exam for diabetic retinopathy for people "
                   "with diabetes and a glaucoma screening every 12 months for people "
                   "at high risk, and may cover &ldquo;certain diagnostic tests and treatments "
                   "(including treatment with certain injectable drugs) if you have "
                   "age-related macular degeneration&rdquo;, usually at 20% of the "
                   "Medicare-approved amount after the Part B deductible. "
                   "Original Medicare does not pay for routine eye exams for glasses "
                   "(&ldquo;Medicare doesn&rsquo;t cover routine eye exams&rdquo;, "
                   "Medicare.gov says) and Part B doesn&rsquo;t usually cover "
                   "eyeglasses, except one pair after each cataract surgery that "
                   "implants a lens; some Medicare Advantage Plans offer extra vision "
                   "benefits, so a parent in one should ask the plan. A parent "
                   "who is a veteran may qualify for VA blind and low-vision "
                   "rehabilitation, including at the Hines VA Blind Rehabilitation "
                   "Center in Hines, Illinois."),
        "sources": srcs("medicare_eye_diabetes", "medicare_glaucoma", "medicare_amd",
                        "medicare_eye_routine", "medicare_eyeglasses",
                        "medicare_cataract", "va_vision_care", "va_low_vision",
                        "va_hines_brc", "il_oib", "medicare_health_plans"),
        "body": [
            ("What Original Medicare pays for", [
                "<p>Medicare.gov&rsquo;s coverage pages split eye care into medical "
                "care, which Part B (Medical Insurance) can cover, and routine vision "
                "care, which it does not. On the medical side:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Diabetic eye disease.</strong> Part B covers eye exams "
                "for diabetic retinopathy. Who is eligible: &ldquo;You must have "
                "diabetes.&rdquo; How often: &ldquo;Once a year.&rdquo; The exam "
                "must come from an eye doctor who is legally allowed to do the test "
                "in your state.</li>"
                "<li><strong>Glaucoma.</strong> Part B covers a glaucoma screening "
                "&ldquo;Once every 12 months&rdquo; for people at high risk, which "
                "Medicare.gov defines as at least one of: &ldquo;You have "
                "diabetes.&rdquo;, &ldquo;You have a family history of "
                "glaucoma.&rdquo;, &ldquo;You&rsquo;re African American and 50 or "
                "older.&rdquo; or &ldquo;You&rsquo;re Hispanic and 65 or "
                "older.&rdquo;</li>"
                "<li><strong>Age-related macular degeneration.</strong> &ldquo;Part B "
                "may cover certain diagnostic tests and treatments (including "
                "treatment with certain injectable drugs) if you have age-related "
                "macular degeneration.&rdquo;</li>"
                "<li><strong>Cataracts.</strong> Medicare.gov says Part B may cover "
                "cataract surgery that implants conventional intraocular lenses "
                "&ldquo;depending on where you live&rdquo;, without saying where; "
                "ask the surgeon&rsquo;s office to confirm coverage before surgery. "
                "Part B covers "
                "&ldquo;one pair of eyeglasses with standard frames (or one set of "
                "contact lenses) after each cataract surgery that implants an "
                "intraocular lens.&rdquo;</li></ul>",
                "<p>For each of these, after the Part B deductible your parent "
                "usually pays 20% of the Medicare-approved amount. Medicare.gov adds "
                "a facility copayment when the exam, screening or macular "
                "degeneration treatment is given in a hospital outpatient setting; "
                "for macular degeneration the 20% applies to the drug as well as the "
                "doctor&rsquo;s services. For covered cataract surgery in a hospital "
                "outpatient setting or ambulatory surgical center, your parent pays "
                "20% of the Medicare-approved amount to both the facility and the "
                "surgeon; in a doctor&rsquo;s office, 20% of the Medicare-approved "
                "amount for both the intraocular lens and the surgery to implant it, "
                "in each case after the Part B deductible. For the glasses after "
                "cataract surgery, "
                "&ldquo;You pay any additional costs for upgraded frames&rdquo;, and "
                "Medicare pays only a supplier that participates in Medicare.</p>",
            ]),
            ("What Original Medicare does not pay for", [
                "<p>&ldquo;Medicare doesn&rsquo;t cover routine eye exams&rdquo; "
                "for eyeglasses or contact lenses, and Medicare.gov says Part B "
                "doesn&rsquo;t usually cover eyeglasses or contact lenses either: "
                "outside the pair after cataract surgery, your parent pays all "
                "costs.</p>",
                "<p>Families also ask about magnifiers, reading machines and other "
                "low-vision aids. None of the Medicare.gov coverage pages read for this guide "
                "mentions them, so this guide does not say Medicare pays for them. "
                "Before buying one on the assumption that Medicare will pay, ask the "
                "supplier and your parent&rsquo;s doctor to confirm in writing how "
                "it will be billed. For equipment Medicare does cover at home, see "
                '<a href="/guides/medicare-durable-medical-equipment-coverage/">Does '
                "Medicare pay for a wheelchair, walker or hospital bed at "
                "home?</a></p>",
            ]),
            ("If your parent has a Medicare Advantage Plan", [
                "<p>The rules above are for Original Medicare. Medicare.gov says "
                "&ldquo;Medicare health plans are another way to get your Part A "
                "(Hospital Insurance) and Part B (Medical Insurance) benefits instead "
                "of Original Medicare&rdquo;, so a parent in a Medicare Advantage "
                "Plan gets Part B&rsquo;s medical eye care through the plan, at the "
                "plan&rsquo;s own costs and rules; ask the plan. Medicare.gov&rsquo;s "
                "pages on routine eye exams and on eyeglasses both say some Medicare "
                "Advantage Plans (Part C) offer extra benefits Original Medicare does "
                "not cover, &ldquo;like vision, hearing, or dental&rdquo;, and to "
                "contact the plan for more information. Call the number on your "
                "parent&rsquo;s plan card and ask what the plan pays for eye exams, "
                "glasses and low-vision aids. Free, unbiased help comparing plans is "
                "described in "
                '<a href="/guides/illinois-senior-health-insurance-program/">who can '
                "help your parent choose a Medicare plan for free</a>.</p>",
            ]),
            ("If your parent is a veteran", [
                "<p><strong>Eye care.</strong> VA.gov says: &ldquo;If you have VA "
                "health care benefits, we&rsquo;ll cover your routine eye exams and "
                "preventive vision testing (like testing for glaucoma).&rdquo; That "
                "depends on your parent qualifying for VA health care: the same page "
                "says &ldquo;If you qualify for VA health care benefits, you may be "
                "able to get some or all of your vision care through VA&rdquo;, and "
                "points a veteran who is not sure to VA&rsquo;s check of whether they "
                "can get VA health care benefits. VA "
                "covers the cost of eyeglasses for a veteran who meets at least one "
                "of its listed requirements. They include a compensable "
                "service-connected disability, and an increased pension based on "
                "being permanently housebound and in need of regular aid and "
                "attendance (see "
                '<a href="/guides/va-aid-and-attendance-benefit/">VA Aid and '
                "Attendance</a>). They also include vision problems caused by an "
                "illness or its treatment for which the veteran receives VA care, "
                "with diabetes, stroke and &ldquo;Geriatric chronic illnesses&rdquo; "
                "among VA.gov&rsquo;s examples. VA.gov says to "
                "ask the prosthetic representative at the nearest VA medical center "
                "or clinic.</p>",
                "<p><strong>Low-vision rehabilitation.</strong> For a veteran who is "
                "blind or has low vision, VA.gov lists services including "
                "vision-enhancing devices and training in how to use them, training "
                "in visual skills for everyday tasks such as reading, cooking and "
                "managing medicines, orientation and mobility training, counseling, "
                "and &ldquo;Family-centered care that helps your family learn how to "
                "support you as you adjust to blindness&rdquo;. Care may be "
                "outpatient or in an inpatient clinic for a short stay. To start, "
                "VA.gov says to &ldquo;contact the Visual Impairment Services Team "
                "(VIST) coordinator at your nearest VA medical center.&rdquo;</p>",
                "<p><strong>The Hines Blind Rehabilitation Center.</strong> One "
                "inpatient centre is in Illinois, on the Edward Hines, Jr. VA "
                "Hospital campus in Hines, Illinois. Its page describes itself as the "
                "&ldquo;first and largest Blind Rehabilitation Center within the "
                "VA&rsquo;s nationwide healthcare system&rdquo; and says: &ldquo;All "
                "honorably discharged Veterans with significant or severe vision loss "
                "are eligible for blind rehabilitation services. The cause of vision "
                "loss need not be related to a Veteran&rsquo;s active duty "
                "service.&rdquo; Besides inpatient training it lists outpatient "
                "training for local veterans who travel to the centre each day, "
                "in-home training and remote training by telephone or video. To "
                "apply, the page says to contact the veteran&rsquo;s VIST "
                "coordinator; to find out who that is, it says to contact the local "
                "VA hospital or the centre itself.</p>",
            ]),
            ("Help in Illinois for people 55 and older", [
                "<p>Illinois runs an Older Blind (OIB) Program through the Illinois "
                "Department of Human Services, Division of Rehabilitation Services. "
                "The state&rsquo;s grant listing for it says its purpose is &ldquo;to "
                "provide services for individuals age 55 or older whose blindness or "
                "low vision makes competitive employment difficult to obtain but for "
                "whom independent living goals are feasible.&rdquo; The services it "
                "lists include assistive technology devices and training, low vision "
                "therapy related to optical aids, orientation and mobility training, "
                "daily living skills training, and counseling and support groups.</p>",
                "<p>That listing is written for the organisations the state funds to "
                "deliver the programme, not for families: it does not say which "
                "organisation serves Evanston or how a family applies. Ask the "
                "Division of Rehabilitation Services which provider covers your "
                "parent&rsquo;s area.</p>",
            ]),
            ("When failing sight changes where your parent can live", [
                "<p>If failing sight is making it harder for your parent to manage "
                "at home, "
                '<a href="/guides/parent-keeps-falling-at-home-illinois/">what to do '
                "when a parent keeps falling at home</a> and "
                '<a href="/guides/home-care-or-assisted-living-illinois/">home care '
                "or assisted living</a> set out the choices, and the "
                '<a href="/">six-question assessment</a> can help you see which '
                "level of care fits.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>The pages read for this guide do not say whether Original "
                "Medicare pays for low-vision aids or low-vision rehabilitation, "
                "which organisation delivers Illinois&rsquo;s Older Blind Program "
                "near Evanston, or what a given Medicare Advantage plan covers. "
                "They say who pays, not what causes vision loss or how it is "
                "treated: ask your parent&rsquo;s eye doctor about that.</p>",
            ]),
        ],
    },
    {
        "slug": "parent-hearing-loss-hearing-aids-illinois",
        "bridge": ("Knowing who pays for hearing aids is a different question from "
                   "knowing how much help your parent now needs to manage day to "
                   "day."),
        "reviewed": "2026-12-05",
        "title": "Parent Losing Their Hearing: Who Pays for Hearing Aids in Illinois",
        "h1": "Our parent is losing their hearing: does Medicare pay for hearing aids, and what help is there in Illinois?",
        "desc": ("Medicare Part B covers some hearing tests but not hearing aids. "
                 "What Medicare Advantage, Illinois Medicaid and the VA may pay, "
                 "and Illinois protections."),
        "intent": "does medicare cover hearing aids free hearing aids for seniors illinois medicaid VA parent hearing loss",
        "answer": ("<strong>Original Medicare pays for some hearing tests, not for "
                   "hearing aids.</strong> Medicare.gov says &ldquo;Medicare "
                   "doesn&rsquo;t cover hearing aids or exams for fitting hearing "
                   "aids&rdquo;, so a parent with Original Medicare pays all costs for them, while Part B "
                   "covers diagnostic hearing and balance exams when a doctor or "
                   "other health care provider orders them to find out whether your "
                   "parent needs medical treatment, usually at 20% of the "
                   "Medicare-approved amount after the Part B deductible. Some "
                   "Medicare Advantage Plans offer hearing benefits, so a parent in "
                   "one should ask the plan. A parent with an Illinois medical card "
                   "may be able to get hearing aids on a doctor&rsquo;s referral, and "
                   "a veteran enrolled in VA health care can get hearing aids from VA "
                   "at no charge when a VA audiologist recommends them."),
        "sources": srcs("medicare_hearing_aids", "medicare_hearing_exams",
                        "idhhc_hearing_aids", "hfs_audiology_handbook",
                        "va_audiology", "va_psas_hearing_aids"),
        "body": [
            ("What Original Medicare pays for", [
                "<p>Medicare.gov&rsquo;s page on hearing and balance exams says "
                "Part B (Medical Insurance) &ldquo;covers diagnostic hearing and "
                "balance (fall risk) exams if your doctor or other health care "
                "provider orders them to find out if you need medical "
                "treatment.&rdquo; After your parent meets the Part B deductible, "
                "they pay 20% of the Medicare-approved amount, and in a hospital "
                "outpatient setting they also pay the hospital a copayment. "
                "Medicare.gov adds that what your parent owes depends on things "
                "such as other insurance they may have, how much the doctor charges "
                "and whether the doctor accepts assignment.</p>",
                "<p>Your parent does not always need an order first. The same page "
                "says: &ldquo;You can visit an audiologist once every 12 months "
                "without an order from your health care provider&rdquo;, but only "
                "for &ldquo;Non-acute hearing conditions (like hearing loss that "
                "happens over many years)&rdquo; and for diagnostic services related "
                "to hearing loss treated with surgically implanted hearing "
                "devices.</p>",
            ]),
            ("What Original Medicare does not pay for", [
                "<p>Medicare.gov is plain about this: &ldquo;Medicare doesn&rsquo;t "
                "cover hearing aids or exams for fitting hearing aids&rdquo;, and "
                "a parent with Original Medicare pays all costs for services Medicare does not cover, "
                "&ldquo;including hearing aids and exams.&rdquo; Even after a "
                "hearing test Medicare covers, Original Medicare does not pay for "
                "the hearing aids or for the exam to fit them.</p>",
            ]),
            ("If your parent has a Medicare Advantage Plan", [
                "<p>Medicare.gov&rsquo;s hearing aids page says: &ldquo;Some "
                "Medicare Advantage Plans (Part C) offer extra benefits that "
                "Original Medicare doesn&rsquo;t cover - like vision, hearing, or "
                "dental. Contact the plan for more information.&rdquo; Call the "
                "number on your parent&rsquo;s plan card and ask whether the plan "
                "pays toward hearing aids, which hearing aid providers it uses and "
                "what your parent would pay. If your parent is choosing a plan, free "
                "and unbiased help comparing plans is described in "
                '<a href="/guides/illinois-senior-health-insurance-program/">who can '
                "help your parent choose a Medicare plan for free</a>.</p>",
            ]),
            ("If your parent has Illinois Medicaid (a medical card)", [
                "<p>The Illinois Deaf and Hard of Hearing Commission&rsquo;s hearing "
                "aid page lists the Department of Human Services&rsquo; Application "
                "for Benefits Eligibility (ABE), used to apply for SNAP, cash or "
                "medical assistance based on income, and says: &ldquo;If approved in "
                "qualifying for services/medical card, you may be eligible to "
                "receive hearing aids upon referral from a Doctor.&rdquo; If your "
                "parent may qualify for Medicaid, "
                '<a href="/guides/illinois-medicaid-long-term-care/">how Illinois '
                "Medicaid pays for long-term care</a> explains the application.</p>",
                "<p>Illinois Medicaid&rsquo;s own rules for hearing aid providers are "
                "in the Department of Healthcare and Family Services&rsquo; Handbook "
                "for Providers of Audiology Services, issued January 11, 2019. It is "
                "written for providers, not families, but it shows what to ask "
                "for:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>What is covered.</strong> Audiologists are authorized to "
                "provide hearing tests, hearing aid related testing and evaluation, "
                "counseling, fitting and the sale of the hearing aid itself, and the "
                "handbook says &ldquo;Coverage also includes provision of hearing aid "
                "accessories, replacement of parts, and repairs.&rdquo;</li>"
                "<li><strong>A referral first.</strong> An audiologist who bills the "
                "Department must have a referral in the patient&rsquo;s file from a "
                "practitioner such as an otologist, otolaryngologist, primary care "
                "physician, advanced practice nurse or physician assistant.</li>"
                "<li><strong>A minimum hearing loss.</strong> The handbook sets "
                "hearing-test thresholds that must be met before the Department pays "
                "for a hearing aid; the audiologist will know them.</li>"
                "<li><strong>A warranty.</strong> A hearing aid provided this way "
                "&ldquo;must include a minimum one-year warranty at no expense to the "
                "Department.&rdquo;</li>"
                "<li><strong>Replacements.</strong> Replacing hearing aids within three "
                "years of the initial or previous purchase needs the Department&rsquo;s "
                "prior approval.</li>"
                "<li><strong>Choice of provider.</strong> An audiologist who sells "
                "hearing aids must tell the patient that they may obtain a hearing aid "
                "from any enrolled provider who can supply the appropriate aid.</li>"
                "<li><strong>Batteries in a nursing home.</strong> &ldquo;HFS covers "
                "hearing aid batteries&rdquo;, but not for a person living in a "
                "long-term care facility: &ldquo;It is the responsibility of the LTC "
                "facility to provide its residents with batteries&rdquo;, because "
                "their cost is included in what the Department pays the "
                "facility.</li></ul>",
                "<p>If your parent is in a HealthChoice Illinois managed care plan, "
                "the handbook says charges are billed to that plan, so ask the plan "
                "which hearing aid providers it uses. The handbook is dated 2019; "
                "before relying on any of these rules, confirm them with the provider "
                "or the plan.</p>",
            ]),
            ("If your parent is a veteran", [
                "<p>VA&rsquo;s audiology service says it provides &ldquo;comprehensive "
                "hearing healthcare, including hearing aids, to all Veterans who are "
                "enrolled and eligible for VA care without administrative "
                "barriers.&rdquo; Audiology &ldquo;is one of the few services that can "
                "be scheduled directly without needing a referral from a primary care "
                "provider or any other healthcare professional.&rdquo;</p>",
                "<p>The steps VA gives: first register for VA health care at the "
                "health administration or enrollment section of a VA medical center "
                "and complete enrollment; once enrolled, schedule a hearing "
                "evaluation at a VA Audiology and Speech Pathology Clinic by phoning "
                "the local VA facility, through VA&rsquo;s online scheduling tool or "
                "by secure message. The audiologist decides whether hearing aids are "
                "needed, and VA&rsquo;s Prosthetic &amp; Sensory Aids Service says: "
                "&ldquo;If hearing aids are recommended and fit, the hearing aids, "
                "repairs, and future batteries will all be at no charge to you, as "
                "long as you maintain VA eligibility for care.&rdquo; If your parent "
                "is not yet enrolled, VA&rsquo;s hearing aids page says a veteran can "
                "enrol online or by mail with Form 10-10EZ as well as in person, and "
                "that the documents "
                "usually needed at registration are a copy of the veteran&rsquo;s "
                "DD214, a driver&rsquo;s license and health insurance information, if "
                "available. Separately from hearing care, "
                '<a href="/guides/va-aid-and-attendance-benefit/">VA Aid and '
                "Attendance</a> explains another VA benefit that can help pay for "
                "care.</p>",
            ]),
            ("Buying hearing aids in Illinois", [
                "<p>The Illinois Deaf and Hard of Hearing Commission says: "
                "&ldquo;Under the Illinois Hearing Instrument Consumer Protection Act, "
                "hearing aid dispensers are required to be licensed and must provide "
                "consumers with a 30-business-day trial period for hearing "
                "aids.&rdquo; Ask for the trial terms in writing before your parent "
                "pays. The Commission&rsquo;s table of Illinois hearing aid laws also "
                "lists a law, in effect since January 1, 2024, that requires a "
                "30-business-day return privilege for all hearing instruments sold "
                "in Illinois. For more information or to file a complaint, the Commission "
                "points to the Illinois Department of Public Health at 217-524-2396 "
                "or 800-547-0466 (TTY).</p>",
                "<p>The same table says that since January 1, 2025 Illinois law "
                "requires coverage of medically necessary hearing instruments and "
                "related services for all individuals, regardless of age, but the "
                "Commission notes that this law &ldquo;only applies to individual or "
                "group policies of accident and health insurance or managed care "
                "plans&rdquo;, and that some plans may be exempt; the page does not "
                "say that it applies to Medicare, a Medicare Advantage plan or a "
                "Medigap policy. If your "
                "parent still has such a policy (for example through a job), check "
                "with the insurer; for questions about whether a plan must follow the "
                "Illinois mandate, or if you believe coverage is being wrongly denied, "
                "the Commission lists the Illinois Department of Insurance&rsquo;s "
                "Consumer Assistance Hotline at 1-866-445-5364.</p>",
                "<p>For financial help or donated hearing aids, the Commission&rsquo;s "
                "page names the Chicago Hearing Society, which relies on donations to "
                "provide hearing aids, and two national organisations that list "
                "possible financial assistance programmes; its page gives the "
                "details.</p>",
            ]),
            ("When hearing loss changes how your parent manages", [
                "<p>If hearing loss is making it harder for your parent to "
                "manage at home, "
                '<a href="/guides/parent-living-alone-lonely-illinois/">My parent '
                "lives alone and is lonely</a> lists Illinois help for isolated older "
                "adults, and "
                '<a href="/guides/home-care-or-assisted-living-illinois/">home care or '
                "assisted living</a> sets out the choices when managing alone is no "
                "longer working. The "
                '<a href="/">six-question assessment</a> can help you see which level '
                "of care fits.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>The pages read for this guide do not say what a given Medicare "
                "Advantage plan pays for hearing aids, what Illinois Medicaid pays "
                "for a hearing aid today, or anything about over-the-counter hearing "
                "aids, so this guide says nothing about them. The Illinois Medicaid "
                "handbook it cites was issued in 2019. The pages say who pays, not "
                "what causes hearing loss or how it is treated: ask your "
                "parent&rsquo;s doctor or audiologist about that.</p>",
            ]),
        ],
    },
    {
        "slug": "parent-dental-dentures-medicare-medicaid-illinois",
        "bridge": ("Knowing who pays for your parent&rsquo;s teeth is a different "
                   "question from knowing how much everyday help they now need."),
        "reviewed": "2026-12-05",
        "title": "Dental Care and Dentures for a Parent: Medicare, Illinois Medicaid, VA",
        "h1": "Does Medicare or Illinois Medicaid pay for our parent's dental care and dentures?",
        "desc": ("Original Medicare pays for dental care only in narrow medical cases. "
                 "What Illinois Medicaid covers for adults, dentures included, and "
                 "what the VA may pay."),
        "intent": "does medicare cover dental dentures seniors does medicaid cover dentures illinois adults VA dental parent",
        "answer": ("<strong>Original Medicare almost never pays for dental "
                   "care.</strong> Medicare.gov says that in most cases Medicare "
                   "doesn&rsquo;t cover dental services like routine cleanings, "
                   "fillings, tooth extractions, or items like dentures and implants; "
                   "it may cover some dental services when your parent is admitted "
                   "as a hospital inpatient for the dental procedure itself, because "
                   "of an underlying medical condition or the severity of the "
                   "procedure, and certain dental services linked to the success of "
                   "specific covered medical treatments. Some Medicare Advantage Plans "
                   "offer dental benefits, so a parent in one should ask the plan. "
                   "Illinois Medicaid does cover dental care for adults: the "
                   "Department of Healthcare and Family Services&rsquo; chart lists "
                   "a yearly oral exam and cleaning, X-rays, fillings, extractions and "
                   "complete dentures (dentures need prior approval). A veteran may "
                   "get some or all dental care through VA, depending on the benefits "
                   "class VA places them in."),
        "sources": srcs("medicare_dental", "medicare_hearing_aids",
                        "hfs_dental", "hfs_adult_dental", "hfs_dental_chart",
                        "hfs_dental_faqs", "va_dental"),
        "body": [
            ("What Original Medicare pays for, and what it does not", [
                "<p>Medicare.gov&rsquo;s dental services page starts from the "
                "rule: in most cases Medicare doesn&rsquo;t cover dental services "
                "&ldquo;like routine cleanings, fillings, tooth extractions "
                "(removals), or items like dentures and implants.&rdquo; A parent with "
                "Original Medicare pays all costs for services Medicare does not cover, "
                "&ldquo;including most dental services.&rdquo;</p>",
                "<p>The page lists the narrow cases where Medicare may cover dental "
                "care:</p>",
                "<ul class=\"res__list\">"
                "<li>&ldquo;Some dental services you get when you&rsquo;re admitted as "
                "a hospital inpatient for your dental procedure, either because of "
                "your underlying medical condition or the severity of the "
                "procedure.&rdquo;</li>"
                "<li>Specific inpatient or outpatient dental services directly related "
                "to certain covered medical treatments, where the dental service is "
                "linked to the success of the medical treatment. Its examples include "
                "an oral exam and dental treatment before a heart valve replacement or "
                "a bone marrow, organ or kidney transplant; a procedure such as a "
                "tooth extraction to treat a mouth infection before cancer treatment "
                "such as chemotherapy; treatment for a complication of head and neck "
                "cancer treatment; and dental or oral exams and the removal of an "
                "oral or dental infection before and while getting Medicare-covered "
                "dialysis for End-Stage Renal Disease.</li></ul>",
                "<p>For Part B-covered dental services, your parent pays 20% of the "
                "Medicare-approved amount after the Part B deductible, plus a "
                "copayment to the facility in an outpatient hospital or other facility "
                "setting. For a Part A-covered inpatient hospital stay, Medicare.gov "
                "gives the Part A deductible for each benefit period as $1,736 in "
                "2026 and $1,776 in 2027. Medicare.gov adds that what your parent "
                "owes depends on things such as other insurance they may have.</p>",
            ]),
            ("If your parent has a Medicare Advantage Plan", [
                "<p>Medicare.gov says: &ldquo;Some Medicare Advantage Plans (Part C) "
                "offer extra benefits that Original Medicare doesn&rsquo;t cover - "
                "like vision, hearing, or dental. Contact the plan for more "
                "information.&rdquo; Call the number on your parent&rsquo;s plan card "
                "and ask what the plan pays for exams, cleanings, extractions and "
                "dentures, and which dentists it uses. If your parent is choosing a "
                "plan, free and unbiased help comparing plans is described in "
                '<a href="/guides/illinois-senior-health-insurance-program/">who can '
                "help your parent choose a Medicare plan for free</a>.</p>",
            ]),
            ("If your parent has Illinois Medicaid (a medical card)", [
                "<p>The Department of Healthcare and Family Services (HFS) says "
                "&ldquo;On July 1, 2014, adult dental services were restored&rdquo;. "
                "Its chart of covered dental services marks these for adults (over "
                "age 20):</p>",
                "<ul class=\"res__list\">"
                "<li>An oral exam, limited to one every 12 months, and X-rays.</li>"
                "<li>A cleaning once every 12 months.</li>"
                "<li>Fillings (amalgams and resins), crowns and root canals; crowns "
                "need prior approval.</li>"
                "<li>Extractions; surgical extractions need prior approval.</li>"
                "<li>Deep cleaning (scaling and root planing), with prior approval, "
                "and sedation: nitrous oxide, and general anesthesia or IV sedation "
                "with prior approval.</li>"
                "<li>Complete dentures (upper and lower) and denture relines, both "
                "with prior approval. The chart marks partial dentures and bridges "
                "for children, not for adults.</li></ul>",
                "<p>Prior approval means the work must be approved before it is "
                "done, so ask the dentist to get approval before your parent is "
                "fitted for dentures.</p>",
                "<p><strong>Finding a dentist who takes the card.</strong> HFS says "
                "managed care members &ldquo;will need to contact the phone number on "
                "the back on the membership card to receive help with finding a "
                "dentist enrolled in their Managed Care Plan.&rdquo; Adults enrolled in "
                "Medicaid but not in a managed care plan should visit DentaQuest or "
                "call 1-888-286-2447. HFS&rsquo;s dental questions page also lists, "
                "under helpful web sites, local health departments and federally "
                "qualified health centers.</p>",
                "<p>If your parent may qualify for Medicaid, "
                '<a href="/guides/illinois-medicaid-long-term-care/">how Illinois '
                "Medicaid pays for long-term care</a> explains the application.</p>",
            ]),
            ("If your parent is a veteran", [
                "<p>VA.gov says: &ldquo;If you qualify for VA dental care benefits, "
                "you may be able to get some or all of your dental care through "
                "VA.&rdquo; Which care depends on factors such as military service "
                "history and current health and living situation; VA places each "
                "veteran in a benefits class. Among them:</p>",
                "<ul class=\"res__list\">"
                "<li>A service-connected dental disability or condition for which the "
                "veteran receives compensation, being a former prisoner of war, or "
                "service-connected disabilities rated 100% disabling, or disability "
                "compensation at the 100% disabling rate for being unable to work "
                "because of service-connected conditions (in both cases not on a "
                "temporary rating): VA lists &ldquo;Any needed dental care&rdquo;.</li>"
                "<li>A veteran who gets VA care or is scheduled for inpatient care for "
                "a health condition, and has a dental issue that a VA dental care "
                "provider finds is making that condition harder to treat: care for "
                "that dental issue.</li>"
                "<li>A veteran who currently gets inpatient care &ldquo;in a hospital, "
                "nursing home, or other supervised homelike care setting (called "
                "domiciliary care)&rdquo;: dental services a VA dental care provider, "
                "working with the primary care provider, concludes are needed to "
                "manage a health condition a doctor is currently treating.</li></ul>",
                "<p>To use any of them, your parent must be enrolled in VA health "
                "care: a veteran who is not yet enrolled applies first (VA&rsquo;s "
                "online form is the 10-10EZ health care application), and one who is "
                "already enrolled does not need to reapply. A veteran who does not "
                "qualify may be able to buy dental insurance at a reduced cost "
                "through the VA Dental Insurance Program (VADIP) if signed up for VA "
                "health care. A parent who is a veteran&rsquo;s dependent and signed "
                "up for CHAMPVA, VA&rsquo;s health insurance program for dependents "
                "of veterans, may be able to buy it too. If your "
                "parent is a veteran, "
                '<a href="/guides/va-aid-and-attendance-benefit/">VA Aid and '
                "Attendance</a> explains another VA benefit that can help pay for "
                "care.</p>",
            ]),
            ("When dental problems are a sign of a bigger change", [
                "<p>If your parent is no longer managing everyday care at home, "
                '<a href="/guides/home-care-or-assisted-living-illinois/">home care or '
                "assisted living</a> sets out the choices, and the "
                '<a href="/">six-question assessment</a> can help you see which level '
                "of care fits.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>The pages read for this guide do not say what a given Medicare "
                "Advantage plan pays for dental care, what Illinois Medicaid pays a "
                "dentist for any service, or how dental care is arranged for a "
                "resident of an Illinois nursing home or assisted living. The HFS "
                "chart of covered services carries no date; confirm coverage with "
                "the dentist or your parent&rsquo;s plan before treatment.</p>",
            ]),
        ],
    },
    {
        "slug": "home-modifications-stair-lift-ramp-illinois",
        "bridge": ("Paying for a ramp or a grab bar is a different question from "
                   "knowing whether your parent can safely go on living at home at "
                   "all."),
        "reviewed": "2026-12-05",
        "title": "Stair Lifts, Grab Bars and Ramps: Home Modifications in Illinois",
        "h1": ("Does Medicare pay for a stair lift, grab bars or a ramp, and who "
               "else helps pay for home changes in Illinois?"),
        "desc": ("Medicare&rsquo;s own rules on grab bars and stairway lifts, when a "
                 "Medicare Advantage plan may cover a home modification, and what "
                 "the VA&rsquo;s HISA grant pays a veteran."),
        "intent": "does medicare cover a stair lift / grab bars / ramp — home modifications Illinois",
        "answer": ("<strong>Original Medicare&rsquo;s national equipment list denies "
                   "grab bars and a stairway lift, and this guide found no Medicare "
                   "coverage decision for a ramp.</strong> CMS&rsquo;s national coverage list for "
                   "durable medical equipment gives grab bars this decision: "
                   "&ldquo;Deny - self-help device; not primarily medical in nature "
                   "(§1861(n) of the Act).&rdquo; A stairway lift gets the same "
                   "decision CMS gives a home elevator: &ldquo;Deny - convenience "
                   "item; not primarily medical in nature (§1861(n) of the "
                   "Act).&rdquo; Some Medicare Advantage plans may cover a permanent "
                   "ramp or a widened doorway as an extra benefit for an enrollee "
                   "with a serious chronic condition, but it is the plan&rsquo;s "
                   "choice, not a guarantee. A veteran may be able to use the "
                   "VA&rsquo;s HISA grant for a ramp, though VA funds a stair lift a "
                   "different way. In Illinois, the Department on Aging directs "
                   "families asking about home modifications to their local Area "
                   "Agency on Aging and the Senior HelpLine at 1-800-252-8966."),
        "sources": srcs("cms_dme_ncd", "mln_not_covered", "cms_ssbci_2019",
                        "cms_ma_cy2025_fs", "va_hisa_directive",
                        "va_hisa_fayetteville", "va_form_10_0103",
                        "idoa_state_federal_book", "idoa_ccp", "idoa_inhome"),
        "body": [
            ("What Medicare&rsquo;s own rules say about grab bars, stair lifts and ramps", [
                "<p>Medicare&rsquo;s general rule for durable medical equipment "
                "(DME) is about treatment, not convenience. CMS&rsquo;s own "
                "booklet on what Medicare does not cover explains: &ldquo;We "
                "don't cover personal comfort items because these items don't "
                "meaningfully contribute to treating a patient's illness, injury, "
                "or the functioning of a malformed body member.&rdquo;</p>",
                "<p>Applying that standard, CMS&rsquo;s national Durable Medical "
                "Equipment Reference List gives two specific decisions that cover "
                "two of the three things families ask about. For grab bars: "
                "&ldquo;Deny - self-help device; not primarily medical in nature "
                "(§1861(n) of the Act).&rdquo; For a stairway elevator, the "
                "list points to its entry for Elevators and gives it the same "
                "decision: &ldquo;Deny - convenience item; not primarily medical "
                "in nature (§1861(n) of the Act).&rdquo;</p>",
                "<p>The same reference list has no separate entry for a ramp. This "
                "guide could not find a national Medicare coverage decision that "
                "names a ramp specifically, so we are not publishing one. A "
                "ramp is a structural change to the house rather than equipment "
                "that itself treats an illness, which is the same reasoning "
                "behind the grab-bar and elevator denials above &mdash; but if a "
                "DME supplier tells your parent a ramp is covered, ask for that "
                "in writing before you rely on it. See our "
                '<a href="/guides/medicare-durable-medical-equipment-coverage/">'
                "guide to what Medicare does pay for at home</a> for the "
                "equipment it does cover, such as a wheelchair, walker or "
                "hospital bed.</p>",
            ]),
            ("A Medicare Advantage plan may cover a home modification, but only for some enrollees", [
                "<p>Since the Bipartisan Budget Act of 2018, CMS has let Medicare "
                "Advantage (MA) plans offer what it calls Special Supplemental "
                "Benefits for the Chronically Ill (SSBCI). CMS&rsquo;s 2019 memo to "
                "MA plans lists &ldquo;Structural Home Modifications&rdquo; among "
                "the examples: &ldquo;Structural modifications to the home that "
                "may assist in the chronically ill enrollee&rsquo;s overall "
                "function, health, or mobility are permitted if those items and "
                "services have a reasonable expectation of improving or "
                "maintaining the health or overall function of the chronically "
                "ill enrollee (e.g., widening of hallways or doorways, permanent "
                "mobility ramps, easy use doorknobs and faucets).&rdquo;</p>",
                "<p>Two things narrow this. First, it is only for an enrollee who "
                "meets CMS&rsquo;s three-part definition of &ldquo;chronically "
                "ill&rdquo;: one or more comorbid, medically complex chronic "
                "conditions that are life-threatening or significantly limit "
                "health or function; a high risk of hospitalization or other "
                "adverse health outcomes; and a need for intensive care "
                "coordination. Second, SSBCI is optional for a plan to offer at "
                "all, and CMS&rsquo;s 2025 Medicare Advantage final rule added a "
                "requirement that plans back these benefits with supporting "
                "research before offering them, and tightened the marketing "
                "rules so a plan cannot make SSBCI sound available to every "
                "member.</p>",
                "<p>There is no public list of which Illinois plans offer this "
                "benefit, and this guide did not find one. The only way to know "
                "is to ask your parent&rsquo;s own Medicare Advantage plan, or "
                "check its Evidence of Coverage, whether it offers a home "
                "modification benefit and what counts as chronically ill for its "
                "purposes.</p>",
            ]),
            ("If your parent is a veteran: the VA&rsquo;s HISA grant pays for some changes, but not a stair lift", [
                "<p>VA&rsquo;s Home Improvements and Structural Alterations (HISA) "
                "program is a lifetime grant for medically necessary changes to a "
                "veteran&rsquo;s primary home. The national VHA directive governing "
                "it describes the benefit, in a numbered list, as being for "
                "improvements or alterations to the primary residence that: "
                "&ldquo;Are necessary for the continuation of the provision of "
                "home health treatment of the beneficiary&rsquo;s disability; "
                "and/or&rdquo; &ldquo;Provide the beneficiary with access to the "
                "home or to an essential lavatory and sanitary facility.&rdquo; "
                "Elsewhere the directive says the home improvement or structural "
                "alterations project must &ldquo;originate from a medical "
                "prescription.&rdquo; A veteran "
                "eligible for VA medical services, or a servicemember being "
                "medically discharged for a permanent service-connected "
                "disability, can qualify.</p>",
                "<p>A VA medical center&rsquo;s page on the benefit gives the "
                "current lifetime amounts: up to $6,800 for a service-connected "
                "disability, or for a non-service-connected disability if the "
                "veteran has a service-connected rating of at least 50 percent "
                "(&ldquo;no combining or combination of disability percentages is "
                "allowed&rdquo;), and up to $2,000 for a disability that does not "
                "meet that standard.</p>",
                "<p>The national directive&rsquo;s own examples of what HISA covers "
                "include permanent ramps to enter or exit the residence, widening "
                "doorways for wheelchair access, roll-in or barrier-free showers, "
                "lowering kitchen or bathroom counters, and handrails. Its list of "
                "what HISA does <em>not</em> cover is just as specific, and it "
                "answers the stair-lift question directly: medical equipment for "
                "home use, including &ldquo;powered mobile floor based lifts, "
                "overhead ceiling lift that does not require structural "
                "alterations, stair glides, and room air conditioning&hellip; "
                "porch lifts and modular / portable ramps&rdquo; is excluded from "
                "HISA and &ldquo;should be purchased using the Prosthetic "
                "Service&rsquo;s specific purpose funds and not HISA.&rdquo; In "
                "plain terms: a stair lift is not a HISA home modification &mdash; "
                "it is equipment, and a veteran asks the VA Prosthetic and Sensory "
                "Aids Service about funding it that way instead. The directive "
                "also excludes elevators, spa and hot-tub installations, exterior "
                "decking, new construction, home security systems, and routine "
                "maintenance such as replacing a roof or furnace.</p>",
                "<p>To start, ask your parent&rsquo;s VA primary care provider for "
                "the prescription a HISA request needs, and contact the local "
                "Prosthetic and Sensory Aids Service, which handles VA Form "
                "10-0103 (&ldquo;Veterans Application for Assistance in Acquiring "
                "Home Improvements and Structural Alterations&rdquo;) and can say "
                "how much of the lifetime benefit is left. The directive notes "
                "that HISA is complementary to larger, separate VA housing grants "
                "&mdash; Specially Adapted Housing, Special Housing Adaptation and "
                "Temporary Residence Adaptation &mdash; for veterans with more "
                "serious service-connected disabilities; this guide did not "
                "research those grants&rsquo; current amounts, so ask the VA "
                "directly if your parent&rsquo;s disability may qualify. See our "
                '<a href="/guides/va-aid-and-attendance-benefit/">guide to VA Aid '
                "and Attendance</a> for a different VA benefit that can help pay "
                "for care rather than home changes.</p>",
            ]),
            ("Where to ask in Illinois", [
                "<p>The Illinois Department on Aging&rsquo;s own guide to state and "
                "federal programs for older adults names &ldquo;Home Modification "
                "and Repair&rdquo; as its own category of help for a family trying "
                "to stay at home, separate from paid in-home care: &ldquo;Home "
                "modifications may include structural changes, such as adding a "
                "wheelchair ramp, widening doors or reinforcing a bathroom wall to "
                "safely install grab bars by a bathtub or commode.&rdquo; For "
                "programs that may be available in your area, the same page "
                "says: &ldquo;contact your Area Agency on Aging&hellip; You may "
                "also contact the Illinois Department on Aging Senior HelpLine at "
                "1-800-252-8966; 711 (TRS), e-mail: aging.ilsenior@illinois.gov.&rdquo; "
                "It does not name one statewide program or a dollar limit, so this "
                "guide is not publishing either &mdash; your Area Agency on Aging "
                "can say what is actually available near Evanston.</p>",
                "<p>One thing worth knowing before you call: this is a separate "
                "track from the Community Care Program (CCP), the "
                "Department on Aging&rsquo;s main paid in-home-services program "
                "for people 60 and older. Illinois Department on Aging pages "
                "describing CCP and its in-home services do not list a home or "
                "environmental modification among them; the department&rsquo;s "
                "page on in-home care lists &ldquo;environmental modification&rdquo; "
                "only as a service for people under 60 with a severe disability, "
                "not as part of CCP. So if your parent is 60 or older and already "
                "working with a CCP case coordinator, a ramp or grab bars still "
                "goes through the Area Agency on Aging&rsquo;s Home Modification "
                "and Repair contact, not through the CCP care plan. See our "
                '<a href="/guides/illinois-community-care-program/">guide to the '
                "Community Care Program</a> for what CCP does cover.</p>",
            ]),
            ("When a modification is not enough", [
                "<p>A ramp or a grab bar can keep a parent safely at home through "
                "one kind of risk. If falls, confusion or care needs keep growing "
                "despite the changes, "
                '<a href="/guides/parent-keeps-falling-at-home-illinois/">what to '
                "do when a parent keeps falling</a> and "
                '<a href="/guides/home-care-or-assisted-living-illinois/">home '
                "care or assisted living</a> cover the next decisions.</p>",
                "<p>If you are not sure whether home is still the right fit, the "
                'free <a href="/">six-question assessment</a> on this site asks '
                "no name, no email and no phone number, and your answers never "
                "leave your device.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>No source we read states a national Medicare decision on "
                "ramps specifically, so this guide does not publish one either "
                "way. The VA medical center page that gives the current $6,800 "
                "and $2,000 HISA limits carries no effective date, and the "
                "national VHA directive sets the limit by regulation rather than "
                "stating a figure itself; confirm the current amount with the "
                "local Prosthetic and Sensory Aids Service before relying on it. "
                "We also could not find a single statewide Illinois grant program "
                "with a published dollar limit for home modifications &mdash; "
                "Department on Aging materials point families to their Area "
                "Agency on Aging rather than naming one, and whether a given "
                "Medicare Advantage plan sold in Cook County offers a structural "
                "home-modification benefit is something only that plan&rsquo;s own "
                "documents can answer.</p>",
            ]),
        ],
    },
    {
        "slug": "licensed-assisted-living-evanston-idph-list",
        "reviewed": "2026-12-05",
        "bridge": ("A license tells you a community may operate. It cannot tell you "
                   "whether its level of care is the one your parent needs."),
        "title": "Licensed Assisted Living in Evanston, IL: The State's List",
        "h1": "Which assisted living establishments does Illinois license in Evanston?",
        "desc": ("The four assisted living and shared housing establishments that "
                 "IDPH's licensing lookup lists in Evanston, read 5 Dec 2026, with "
                 "the same official facts for each."),
        "intent": "assisted living evanston il list / licensed assisted living evanston",
        "answer": ("<strong>Four.</strong> On 5 December 2026 the Illinois Department "
                   "of Public Health&rsquo;s licensing lookup listed four Assisted "
                   "Living/Shared Housing Establishments with an Evanston address: "
                   "Highlands at Westminster Place, Mather Evanston (The), Three Crowns "
                   "Park and Trulee Evanston. They are listed below in alphabetical "
                   "order with the same facts from the state&rsquo;s record for each. "
                   "This page does not rank, rate or recommend any of them, and the "
                   "lookup itself is always the current record."),
        "sources": srcs("idph_al_div", "idph_llcs_lookup", "idph_alz_plan", "hfs_slf"),
        "body": [
            ("The four establishments on the state&rsquo;s record", [
                "<p>Read from IDPH&rsquo;s Facility Lookup, facility type Assisted "
                "Living/Shared Housing Establishment, on 5 December 2026. Alphabetical "
                "by the name on the record. Each row gives the same fields.</p>",
                "<ul class=\"res__list\">"
                + '<li><strong>Highlands at Westminster Place</strong> (the author of this guide works at Westminster Place; see the note below the list)<br>3131 Simpson Street, Evanston, IL 60201<br>Licensee on the record: Presbyterian Homes<br>License expires: April 9, 2027<br>Units on the record: 85 permanent<br>Alzheimer&rsquo;s Special Care Program on the record: No<br>Most recent annual licensure survey: June 5, 2025</li><li><strong>Mather Evanston (The)</strong><br>425 Davis St, Evanston, IL 60201<br>Licensee on the record: The Mather Evanston<br>License expires: July 21, 2027<br>Units on the record: 10 permanent; 12 Alzheimer&rsquo;s<br>Alzheimer&rsquo;s Special Care Program on the record: Yes<br>Most recent annual licensure survey: July 28, 2026</li><li><strong>Three Crowns Park</strong><br>2323 McDaniel, Evanston, IL 60201<br>Licensee on the record: Three Crowns Park<br>License expires: March 10, 2027<br>Units on the record: 18 Alzheimer&rsquo;s<br>Alzheimer&rsquo;s Special Care Program on the record: Yes<br>Most recent annual licensure survey: April 7, 2026</li><li><strong>Trulee Evanston</strong><br>1815 Norwood Court, Evanston, IL 60201<br>Licensee on the record: Evanston Opco 1 LLC<br>License expires: February 28, 2027<br>Units on the record: 0 permanent; 127 floating; 33 Alzheimer&rsquo;s; 0 independent<br>Alzheimer&rsquo;s Special Care Program on the record: Yes<br>Most recent annual licensure survey: February 4, 2026</li>' +
                "</ul>",
                "<p><strong>A note on Westminster Place.</strong> This guide is "
                "independently developed by an employee of Westminster Place. It is "
                "not an official Westminster Place website, and I receive no "
                "referral fees from Westminster Place. Highlands at Westminster Place "
                "is listed here like the others: the state&rsquo;s record, nothing "
                "more.</p>",
            ]),
            ("What the record shows, and what it does not", [
                "<p>The units line uses the field names on IDPH&rsquo;s record "
                "(permanent, floating, Alzheimer&rsquo;s and independent units) and "
                "the numbers as the record gives them; where the record leaves a "
                "field empty, it is left out here. This guide could not find an "
                "explanation of those field names on IDPH&rsquo;s pages, so it does "
                "not interpret them: ask the community what its units mean for your "
                "parent.</p>",
                "<p>The lookup has one facility type for assisted living and shared "
                "housing, and these records do not say which of the two an "
                "establishment is. Memory care is not a separate license: the record "
                "says whether an establishment has an Alzheimer&rsquo;s Special Care "
                "Program. For what Illinois requires of dementia care in assisted "
                "living, see "
                '<a href="/guides/illinois-memory-care-assisted-living/">memory care '
                "in Illinois assisted living</a>.</p>",
                "<p>Who pays: IDPH&rsquo;s Alzheimer&rsquo;s plan says of this "
                "licensing program: &ldquo;This is a state licensure program with no "
                "federal oversight, as the residents in both assisted living and memory "
                "care areas are private pay through an establishment contract.&rdquo; "
                "Illinois Medicaid&rsquo;s route to assisted-living-style care is a "
                "separate program, the "
                '<a href="/guides/illinois-supportive-living-program/">Supportive '
                "Living Program</a>.</p>",
                "<p>IDPH says it began licensing these establishments in July 2002 and "
                "that all establishments are required to submit an annual renewal "
                "application. A license date can change after this page was read, "
                "so check the lookup before you rely on one.</p>",
            ]),
            ("How to read each record yourself", [
                "<p>Open IDPH&rsquo;s "
                '<a href="https://llcs.dph.illinois.gov/s/facility-lookup">Facility '
                "Lookup</a>, choose the facility type Assisted Living/Shared Housing "
                "Establishment, and open the establishment&rsquo;s record: it has tabs "
                "for the facility, its license and its surveys, where the survey "
                "reports are. For how to read what the state found, see "
                '<a href="/guides/check-illinois-inspection-records/">how to check an '
                "Illinois care community&rsquo;s inspection record</a>, and if "
                "something goes wrong after a move, "
                '<a href="/guides/illinois-care-facility-complaint/">how to report a '
                "problem at an Illinois care facility</a>.</p>",
                "<p>Prices are not on the state&rsquo;s record and are not on this "
                "page. For what assisted living costs in this area, see "
                '<a href="/guides/assisted-living-cost-illinois/">what assisted '
                "living costs in Evanston and Illinois</a>.</p>",
            ]),
        ],
    },
    {
        "slug": "elderly-parent-scammed-illinois",
        "bridge": ("Reporting a scam is a different question from knowing whether your "
                   "parent can still manage money and daily life safely on their own."),
        "reviewed": "2026-12-07",
        "title": "Elderly Parent Keeps Getting Scammed? What to Do in Illinois",
        "h1": "Our elderly parent keeps getting scammed: what do we do in Illinois?",
        "desc": ("Where to report a scam against a parent in Illinois: police, "
                 "Attorney General, FTC, Medicare. When Adult Protective Services "
                 "can step in, and when it cannot."),
        "intent": "elderly parent keeps getting scammed what to do Illinois report scam",
        "answer": ("<strong>Who you report to depends on who took the money.</strong> "
                   "The Illinois Department on Aging says its Adult Protective "
                   "Services (APS) programme investigates financial exploitation by "
                   "someone the older person knows, but &ldquo;does not have the "
                   "authority to investigate fraud or scams (perpetrated by a "
                   "stranger).&rdquo; For a scam by a stranger, the Department says to "
                   "report it to your local police, file a consumer complaint with the "
                   "Illinois Attorney General (or call its Consumer Fraud Hotline, "
                   "1-800-386-5438 in Chicago), and report it to the Federal Trade "
                   "Commission and the FBI&rsquo;s Internet Crime Complaint Center. "
                   "Medicare fraud goes to 1-800-MEDICARE (1-800-633-4227). For money "
                   "taken by a relative, a caregiver or someone else your parent knows, "
                   "which APS can investigate in certain situations, call the APS "
                   "hotline, 1-866-800-1409, 24 hours a day, if your parent lives in the "
                   "community; for a parent in a nursing home the Department gives the "
                   "Illinois Department of Public Health&rsquo;s Nursing Home Complaint "
                   "Hotline, 1-800-252-4343, and for a Supportive Living Program setting "
                   "the SLP Complaint Hotline, 1-844-528-8444."),
        "sources": srcs("idoa_fraud_scams", "idoa_aps_program", "idoa_aps_reporting",
                        "idoa_aps_what_is", "medicare_report_fraud"),
        "body": [
            ("First: a stranger, or someone your parent knows?", [
                "<p>The Department on Aging separates two cases. Its "
                "Adult Protective Services programme has authority to investigate "
                "financial exploitation perpetrated by someone known to the victim, "
                "in certain situations, but it &ldquo;does not have the authority to "
                "investigate fraud or scams (perpetrated by a stranger).&rdquo; So "
                "the first question for a family is who is behind it: a caller, a "
                "website or an online contact your parent has never met, or a "
                "relative, a friend, a paid helper or anyone else your parent "
                "knows.</p>",
                "<p>The Department defines financial exploitation as &ldquo;the "
                "misuse or withholding of a person&rsquo;s resources to the "
                "disadvantage of the person and/or the profit or advantage of "
                "another person.&rdquo; It also says that during Fiscal Year 2024, "
                "&ldquo;financial exploitation was reported more frequently than any "
                "other type of maltreatment&rdquo;.</p>",
            ]),
            ("A scam by a stranger: where to report it", [
                "<p>For a financial scam by a stranger, the Department&rsquo;s "
                "<em>Reporting Fraud &amp; Scams</em> page lists these places to "
                "report it:</p>"
                "<ul><li>your <strong>local law enforcement agency</strong> (the "
                "police where your parent lives);</li>"
                "<li>the <strong>Illinois Attorney General</strong>: an online "
                "consumer complaint, or one of its Consumer Fraud Hotlines: "
                "1-800-386-5438 (Chicago), 1-800-243-0618 (Springfield), "
                "1-800-243-0607 (Carbondale) or 1-866-310-8398 (Spanish-language "
                "hotline);</li>"
                "<li>the <strong>Federal Trade Commission</strong>, with a "
                "report;</li>"
                "<li>the <strong>FBI&rsquo;s Internet Crime Complaint "
                "Center</strong>, with an online complaint.</li></ul>",
                "<p>The same page gives examples of financial scams: romance scams, "
                "grandparent or family scams, calls that pretend to come from Social "
                "Security, the IRS or another government agency, utility scams, tech "
                "support and &ldquo;phantom hacker&rdquo; scams, and fake customer "
                "service. A few of its warnings are worth reading to a parent word "
                "for word:</p>"
                "<ul><li>&ldquo;An online love interest who asks for money, including "
                "gift cards or cryptocurrency, is almost certainly a scam "
                "artist.&rdquo;</li>"
                "<li>Scammers can use artificial intelligence to copy a family "
                "member&rsquo;s voice and ask for bail money or hospital bills; the "
                "Department says not to send anything before talking to a trusted "
                "family member or friend, and to &ldquo;consider having a family "
                "codeword to use for real emergencies.&rdquo;</li>"
                "<li>For a call that seems to come from a government agency: "
                "&ldquo;Confirm you are talking to a real government agency by "
                "calling the phone number listed on the agency&rsquo;s official "
                "website or in the phone book.&rdquo;</li>"
                "<li>&ldquo;Honest tech companies will not contact you unsolicited, "
                "by phone, email or text message, to notify you of a "
                "problem.&rdquo;</li></ul>",
            ]),
            ("Medicare and Medicaid fraud", [
                "<p>If someone has used your parent&rsquo;s Medicare number, or "
                "Medicare statements show care your parent never had, Medicare.gov "
                "says: &ldquo;If you suspect fraud call 1-800-MEDICARE "
                "(1-800-633-4227) or Report Medicare Fraud online.&rdquo; A parent "
                "in a Medicare Advantage Plan or a Medicare drug plan can also call "
                "the Investigations Medicare Drug Integrity Contractor (I-MEDIC) at "
                "1-877-7SAFERX (1-877-772-3379).</p>",
                "<p>Medicare.gov adds that &ldquo;Medicare will never call you to "
                "sell you anything or visit you at your home.&rdquo; The Department "
                "on Aging warns: &ldquo;Never give your Medicare number to someone "
                "who contacts you out of the blue.&rdquo; It suggests checking "
                "Medicare Summary Notices and Explanations of Benefits every month "
                "for anything your parent did not request or receive, and it names "
                "AgeOptions as the administrator of the statewide Senior Medicare "
                "Patrol (SMP) programme. For calling Medicare on your parent&rsquo;s "
                "behalf, see <a href=\"/guides/call-medicare-for-parent-"
                "authorization/\">our guide on calling Medicare for a "
                "parent</a>.</p>",
                "<p>If you suspect a Medicaid provider (the Department&rsquo;s "
                "examples include a Community Care Program provider, a home care "
                "aide or a nursing home) of fraud, the Department says to "
                "report it to the Illinois Department of Healthcare and Family "
                "Services Office of the Inspector General or to the Attorney "
                "General&rsquo;s Medicaid Fraud Control Unit. Its examples of "
                "provider fraud include billing for services not provided and "
                "&ldquo;clocking in but not working the shift/assigned "
                "hours&rdquo;.</p>",
            ]),
            ("Money taken by someone your parent knows: Adult Protective Services", [
                "<p>When the person taking money is a relative, a caregiver or "
                "someone else your parent knows and your parent lives in the "
                "community, call the statewide 24-hour Adult "
                "Protective Services hotline, <strong>1-866-800-1409</strong> (711 "
                "for Illinois Relay). APS investigates reports about adults aged 60 "
                "or older, and adults aged 18 to 59 with disabilities, who live in "
                "the community. For a parent who lives in a nursing home, the "
                "Department gives a different number: the Illinois Department of "
                "Public Health&rsquo;s Nursing Home Complaint Hotline, "
                "1-800-252-4343. For a Supportive Living Program setting it is the "
                "SLP Complaint Hotline, 1-844-528-8444.</p>",
                "<p>&ldquo;Anyone can report a case of abuse.&rdquo; The Department "
                "says people who report in good faith are immune from criminal or "
                "civil liability, that the reporter&rsquo;s identity is not "
                "disclosed without their written permission or a court order, and "
                "that &ldquo;Anonymous reports are accepted.&rdquo; Before you call, "
                "it asks you to be ready with your parent&rsquo;s name, address, "
                "telephone number and general condition; who you believe is taking "
                "the money and their relationship to your parent; what makes you "
                "believe it is happening; and whether your parent is in immediate "
                "danger.</p>",
                "<p>Our guide to <a href=\"/guides/illinois-elder-abuse-reporting/\">"
                "suspected elder abuse or neglect at home in Illinois</a> explains "
                "what happens after an APS report. For a parent who lives in an "
                "assisted living or another care facility, see "
                "<a href=\"/guides/illinois-care-facility-complaint/\">how to report "
                "a problem at an Illinois care facility</a>.</p>",
            ]),
            ("When it keeps happening", [
                "<p>The Department notes that a person being exploited may be "
                "&ldquo;fearful of reporting abuse, neglect, or financial "
                "exploitation, thinking it could lead to further harm, long-term "
                "care facility placement, or total abandonment&rdquo;, and that "
                "victims &ldquo;may suffer from some form of dementia or physical "
                "impairment&rdquo;.</p>",
                "<p>If repeated scams are part of a wider change in how your parent "
                "is managing, three of our guides cover the next steps: "
                "<a href=\"/guides/dementia-evaluation-parent-illinois/\">how to get "
                "a parent evaluated for memory problems</a>, "
                "<a href=\"/guides/illinois-power-of-attorney-for-property/\">the "
                "Illinois Power of Attorney for Property</a>, which lets your parent "
                "name someone to handle money matters, and "
                "<a href=\"/guides/illinois-money-management-program/\">the Illinois "
                "programme that helps older people pay their bills</a>. Whether a "
                "parent needs more help at home or a different place to live is a "
                "separate question; the <a href=\"/\">six-question assessment</a> is "
                "a place to start.</p>",
            ]),
        ],
    },
    {
        "slug": "does-medicare-pay-for-palliative-care",
        "bridge": ("Palliative care answers how your parent is cared for through a "
                   "serious illness right now, not whether where they live still "
                   "fits that illness."),
        "reviewed": "2026-12-07",
        "title": "Does Medicare Pay for Palliative Care?",
        "h1": "Does Medicare pay for palliative care?",
        "desc": ("Medicare may cover palliative care through home health or regular "
                 "doctor visits, with no separate benefit. How it differs from "
                 "hospice, and what the VA offers."),
        "intent": "coverage question",
        "answer": ("<strong>Often, yes, but not as a separate benefit to sign up "
                   "for.</strong> Medicare.gov says &ldquo;Medicare may cover "
                   "services that are part of palliative care, even if you "
                   "don&rsquo;t choose hospice. For example, Medicare may cover "
                   "these services through the home health benefit if you&rsquo;re "
                   "eligible.&rdquo; For a parent on Original Medicare who "
                   "qualifies for home health (homebound and needing part-time or "
                   "intermittent skilled care), Medicare.gov names &ldquo;Medically "
                   "necessary comfort care (palliative care) to help manage "
                   "symptoms and improve your quality of life, even if you "
                   "aren&rsquo;t terminally ill or your condition isn&rsquo;t "
                   "expected to improve&rdquo; as a covered home health service "
                   "under Parts A and B. In a Medicare Advantage or other Medicare "
                   "health plan, Medicare.gov says to &ldquo;check with your plan "
                   "for more information about your home health benefits.&rdquo; "
                   "For a parent on Original Medicare, outside home health, "
                   "CMS&rsquo;s Innovation Center wrote in its 2022 report: "
                   "&ldquo;Currently, CMS covers palliative care by paying "
                   "physicians and licensed practitioners on a fee-for-service "
                   "basis&rdquo;, using the ordinary codes for evaluation and "
                   "management, chronic care management, transitional care "
                   "management and advance care planning. A Medicare Advantage "
                   "plan may add more as an optional supplemental benefit, but "
                   "CMS&rsquo;s 2022 report says &ldquo;not all providers offer "
                   "these programs&rdquo;, so ask the plan directly what it offers "
                   "this year. None of this requires the six-month prognosis, or "
                   "the giving up of curative treatment, that hospice requires."),
        "sources": srcs("mhha", "cms_palliative_synthesis", "mhospice", "va_palliative",
                        "mccm", "macp"),
        "body": [
            ("What Medicare means by &ldquo;palliative care&rdquo;", [
                "<p>There is no Medicare.gov page titled &ldquo;palliative care&rdquo; "
                "the way there is for hospice. The clearest official description of "
                "what it actually is comes from the CMS Innovation Center&rsquo;s own "
                "review of its palliative care demonstration projects: &ldquo;Palliative "
                "care focuses on the reduction of distressing symptoms such as pain and "
                "dyspnea to improve the quality of life of persons with serious illness "
                "and their unpaid caregivers.&rdquo; The same page adds that &ldquo;It "
                "involves symptom management and care coordination whether or not the "
                "beneficiary is receiving curative treatment or hospice care.&rdquo;</p>",
                "<p>That last point is the one families most often get backwards. "
                "Palliative care is not a waiting room before hospice, and it is not "
                "only for a terminal diagnosis. It can start at diagnosis of a serious "
                "illness and run alongside treatment meant to cure or control it.</p>",
            ]),
            ("How it differs from hospice", [
                "<p>CMS draws the line directly: &ldquo;the Medicare hospice benefit "
                "requires enrollees to waive payment for treatment of their terminal "
                "condition&rdquo; &mdash; palliative care never requires that trade-off. "
                "Hospice is a formal election: Medicare.gov says your parent&rsquo;s "
                "hospice doctor and regular doctor (if they have one) certify that your "
                "parent is terminally ill, with a life expectancy of 6 months or less, "
                "and your parent signs a statement choosing hospice care instead of "
                "other Medicare-covered treatments for the terminal illness. Palliative "
                "care carries no such certification and no such prognosis "
                "requirement.</p>",
                "<p>If your parent is in a Medicare Advantage or other Medicare health "
                "plan and later chooses hospice, Medicare.gov says: &ldquo;Original "
                "Medicare will cover everything you need related to your terminal "
                "illness once your hospice benefit starts, even if you stay in your "
                "plan.&rdquo;</p>",
                "<p>CMS also describes how the two usually relate in practice: because "
                "palliative care &ldquo;includes advance care planning and support for "
                "the patient&rsquo;s goals of care&rdquo;, it &ldquo;often serves as a "
                "bridge between curative treatment and hospice care&rdquo;. Our guide to "
                "<a href=\"/guides/medicare-hospice-benefit-explained/\">the hospice "
                "benefit</a> covers what changes once that later election is made, and "
                "what it costs.</p>",
            ]),
            ("Who actually pays, and how", [
                "<p>For a parent on Original Medicare, Medicare.gov lists home health "
                "services as covered by Part A and Part B, and names palliative care "
                "directly among what is covered: &ldquo;Medically necessary comfort "
                "care (palliative care) to help manage symptoms and improve your "
                "quality of life, even if you aren&rsquo;t terminally ill or your "
                "condition isn&rsquo;t expected to improve&rdquo;. If your parent is in "
                "a Medicare Advantage Plan or other Medicare health plan, Medicare.gov "
                "says to &ldquo;check with your plan for more information about your "
                "home health benefits.&rdquo; Like every home health service, it still "
                "has to meet home health&rsquo;s own rules: your parent must need "
                "part-time or intermittent skilled care and be homebound.</p>",
                "<p>On Original Medicare, Medicare.gov says &ldquo;You pay nothing for "
                "covered home health services.&rdquo; Before it starts, &ldquo;a doctor "
                "or health care provider (like a nurse practitioner) must see you in "
                "person and confirm you need home health care&rdquo;, and a "
                "Medicare-certified home health agency must provide the care. For an "
                "agency in Illinois, Medicare.gov adds that &ldquo;you may be affected "
                "by a Medicare demonstration program&rdquo;, under which the home "
                "health agency may ask Medicare for a pre-claim review of coverage for "
                "the care.</p>",
                "<p>Away from home health, a parent on Original Medicare has no "
                "separate sign-up. CMS&rsquo;s 2022 report says: &ldquo;Currently, CMS "
                "covers palliative care by paying physicians and licensed practitioners "
                "on a fee-for-service basis&rdquo;, using Medicare claims codes for "
                "evaluation and management, chronic care management, transitional care "
                "management and advance care planning. These are the same physician fee "
                "schedule codes that pay for other visits to your parent&rsquo;s "
                "doctor.</p>",
                "<p>Those visits carry Part B costs. For chronic care management, "
                "Medicare.gov says that after your parent meets the Part B deductible, "
                "they pay coinsurance. For advance care planning, Medicare.gov says "
                "your parent pays nothing if the provider accepts assignment and the "
                "planning is part of the Welcome to Medicare visit or the yearly "
                "Wellness visit; as part of other medical treatment, the Part B "
                "deductible and coinsurance apply.</p>",
                "<p>A Medicare Advantage plan can offer more than that. CMS said in its 2022 report that it "
                "&ldquo;also covers palliative care optionally through Medicare "
                "Advantage supplemental benefits, but not all providers offer these "
                "programs&rdquo;. Whether a specific Illinois plan offers it, and what "
                "it includes, is not something this guide can verify from a federal "
                "page &mdash; ask the plan directly, or check its Summary of "
                "Benefits, before counting on it.</p>",
            ]),
            ("What the VA offers a veteran", [
                "<p>VA.gov describes its own palliative care the same way: &ldquo;"
                "Palliative Care uses comfort care with a focus on relieving suffering "
                "and controlling symptoms&rdquo;, and &ldquo;Palliative Care can be "
                "combined with treatment that is aimed at curing or controlling your "
                "illness.&rdquo; It is delivered by an interdisciplinary team that "
                "VA.gov says includes a medical provider, social worker, nurse, "
                "chaplain and mental health provider.</p>",
                "<p>On who qualifies, VA.gov says: &ldquo;Since Palliative Care is part "
                "of the VHA Standard Medical Benefits Package, all enrolled Veterans "
                "are eligible IF they meet the clinical need for the service.&rdquo; "
                "VA.gov adds: &ldquo;Copays may be charged for Palliative Care.&rdquo; It "
                "does not give amounts, so ask the VA what your parent would pay.</p>",
            ]),
            ("How to actually ask for it", [
                "<p>For a parent on Original Medicare, there is nothing to apply for "
                "separately: raise it with your parent&rsquo;s own doctor at a regular "
                "visit, because CMS&rsquo;s 2022 report says it pays for palliative care "
                "through physicians&rsquo; fee-for-service billing. If your parent is in "
                "a Medicare Advantage plan, the sources cited here do not say how the "
                "plan pays for these visits or which doctors it covers. Call the plan "
                "by name, ask whether it offers palliative care as a supplemental "
                "benefit, and ask about its home health benefits; Medicare.gov tells "
                "plan members to &ldquo;check with your plan for more information about "
                "your home health benefits.&rdquo;</p>",
                "<p>For a veteran, VA.gov gives a direct starting point: &ldquo;If "
                "Palliative Care seems right for you, talk with your primary care "
                "provider.&rdquo; It adds: &ldquo;You can also talk with your VA social "
                "worker about Palliative Care.&rdquo;</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Palliative care is about symptom relief and support through a "
                "serious illness. On its own it says nothing about whether your "
                "parent&rsquo;s current home still works, or whether hospice has become "
                "the better fit &mdash; see "
                "<a href=\"/guides/medicare-hospice-benefit-explained/\">our guide to "
                "the hospice benefit</a> for that later stage. If the open question in "
                "your family is which level of care your parent needs day to day, the "
                "<a href=\"/\">free six-question assessment</a> on this site looks at "
                "that separately. It asks for no name, no email and no phone number, "
                "and your answers never leave your device.</p>",
            ]),
        ],
    },
    # ----------------------------------------------------------------------
    # Who to call in Illinois, 2026-12-07 (ESCG worker, task ACQ-734). The
    # statewide public offices a family anywhere in Illinois can call, each
    # number and hour as printed on the agency's own page on 7 Dec 2026.
    # Evidence: public-office senior resource pages near Evanston lacked
    # these lines (ops/proposals/resource-page-offices-2026-12.md). No
    # private agency, facility or community named.
    # ----------------------------------------------------------------------
    {
        "slug": "illinois-who-to-call",
        "bridge": ("A phone number tells you who can help; it does not tell you "
                   "how much help your parent now needs."),
        "reviewed": "2026-12-07",
        "title": "Who to Call in Illinois When an Older Parent Needs Help",
        "h1": "Who to call in Illinois when an older parent needs help",
        "desc": ("The statewide public lines for an older parent in Illinois: the "
                 "Senior HelpLine, abuse reporting, care facility complaints, "
                 "help at home and caregiver centres."),
        "intent": "statewide / first call",
        "answer": ("<strong>For most first questions, anywhere in Illinois, call "
                   "the Senior HelpLine.</strong> The Illinois Department on "
                   "Aging&rsquo;s Senior HelpLine is 1-800-252-8966, Monday to "
                   "Friday, 8:30 a.m. to 5:00 p.m.; dial 711 for Illinois Relay. "
                   "To report suspected abuse, neglect or exploitation of a parent "
                   "60 or older living in the community, the statewide, 24-hour "
                   "Adult Protective Services Hotline is 1-866-800-1409. For a "
                   "parent living in a nursing facility, the Department points to "
                   "the Illinois Department of Public Health&rsquo;s Nursing Home "
                   "Complaint Hotline, 1-800-252-4343, and for a parent in a "
                   "Supportive Living Program setting to the Department of "
                   "Healthcare and Family Services&rsquo; SLP Complaint Hotline, "
                   "1-844-528-8444."),
        "sources": srcs("idoa_helpline", "idoa_ship", "idoa_aps_program",
                        "idoa_aps_reporting", "idph_ccr", "hfs_slp_complaint",
                        "idoa_ombudsman", "idoa_ccp", "idoa_benefit_access",
                        "idoa_crc", "idoa_crc2", "idph_al_div",
                        "idph_nursing_homes", "idoa_hco"),
        "body": [
            ("Not sure where to start", [
                "<p><strong>Illinois Senior HelpLine</strong>, "
                '<a href="tel:+18002528966">1-800-252-8966</a> (711 for Illinois '
                "Relay), Monday to Friday, 8:30 a.m. to 5:00 p.m. The Department "
                "on Aging says: &ldquo;We can help you locate services in your "
                "community, evaluate your needs and answer your questions, connect "
                "you with local care coordination services, and provide helpful "
                "information, assistance, and literature.&rdquo; It describes the "
                "HelpLine as a connection point for people 60 and older and their "
                "caregivers, whose staff write referrals for care coordination, "
                "the Long-Term Care Ombudsman program, legal services, "
                "transportation, employment and nutrition services, and also take "
                "abuse reports, and appeals and service questions from people "
                "enrolled in the Community Care Program. For a parent who lives in "
                "another state, the Department points to the Eldercare Locator.</p>",
                "<p>Before you call, the Department suggests having your "
                "parent&rsquo;s name, age and address, the services they receive "
                "now, and daytime telephone numbers to hand.</p>",
                "<p><strong>Medicare questions.</strong> The Senior Health "
                "Insurance Program (SHIP) is, in the Department&rsquo;s words, "
                "&ldquo;a free statewide health insurance counseling service for "
                "Medicare beneficiaries and their caregivers&rdquo;. Its page gives "
                "the same number, 1-800-252-8966. "
                '<a href="/guides/illinois-senior-health-insurance-program/">The '
                "SHIP guide</a> explains what a counsellor can help with.</p>"
            ]),
            ("Your parent may be unsafe, abused, neglected or exploited", [
                "<p>To report suspected abuse, neglect, financial exploitation or "
                "self-neglect of someone 60 or older, or of an adult aged 18 to 59 "
                "with a disability, living in the community, call the statewide, "
                "24-hour Adult Protective Services Hotline, "
                '<a href="tel:+18668001409">1-866-800-1409</a>. The Department on '
                "Aging says &ldquo;Anyone can report a case of abuse.&rdquo; and "
                "&ldquo;Anonymous reports are accepted.&rdquo; It also says the "
                "reporter&rsquo;s identity is not disclosed except with the "
                "reporter&rsquo;s written permission or by order of a court. For "
                "more information you can also call the local Adult Protective "
                "Services provider agency for your parent&rsquo;s area, which the "
                "Department&rsquo;s map tool finds.</p>",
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
            ("A care facility is not treating your parent right", [
                "<p><strong>Illinois Department of Public Health.</strong> Its "
                "complaints page gives the Central Complaint Registry Hotline, "
                "800-252-4343, the same number the Department on Aging lists as the "
                "Nursing Home Complaint Hotline, with the hours Monday to Friday, "
                "8:30 a.m. to 4:30 p.m.; IDPH&rsquo;s Nursing Homes page describes "
                "the same number as a 24-hour hotline. Complaints can also be filed "
                "by mail, e-mail, fax or online through IDPH&rsquo;s portal, and "
                "the same office takes complaints about hospitals, home health "
                "agencies and hospices. IDPH also licenses assisted living and "
                "shared housing establishments, and its Assisted Living page links "
                "to a complaint form. Family members may file, and "
                "&ldquo;Complaints may be filed anonymously.&rdquo; The page says "
                "the Department does not disclose the complainant&rsquo;s identity "
                "to the facility, but that you must give your name, address and "
                "phone number if you want written notice that the complaint was "
                "received and of the outcome of the investigation. Complaints are "
                "investigated on a "
                "priority basis, which may take from a few days or weeks to several "
                "months. To check on a long-term care complaint, it gives the "
                "Bureau of Long-Term Care at the same number.</p>",
                "<p><strong>Supportive Living Program.</strong> The Department of "
                "Healthcare and Family Services takes complaints about a Supportive "
                "Living Program provider, its staff, a lack of service or the "
                "quality of care at 1-844-528-8444 or HFS.SLF@illinois.gov. It "
                "says a denied, reduced or terminated service is not a complaint "
                "but goes through its appeal process, and that residents may have "
                "someone represent them or act on their behalf at any time during "
                "the complaint process.</p>",
                "<p><strong>Long-Term Care Ombudsman.</strong> The Department on "
                "Aging describes its Long-Term Care Ombudsman Program as a "
                "resident-directed advocacy program for people in long-term care "
                "settings, free of charge, for current, prospective and former "
                "residents and their friends and relatives. "
                "&ldquo;Ombudsman work is directed by the resident.&rdquo; The "
                "Department lists involuntary transfers or discharges among the "
                "reasons to contact an ombudsman. To reach one, call the Senior "
                "HelpLine, e-mail Aging.SLTCOProgram@illinois.gov, or find the "
                "regional program for your area. For a parent living at home, the "
                "Department&rsquo;s Home Care Ombudsman Program serves older people "
                "and adults with disabilities who are enrolled in a Dual Eligible "
                "Special Needs Plan and receive services from a managed care "
                "organization, or who receive services from one of the four Home "
                "and Community Based Services waiver programs its page names (for "
                "Persons who are Elderly, Persons with Disabilities, Persons with "
                "Brain Injury, and Persons with HIV or AIDS); its page does not "
                "offer it for "
                "home care paid privately. Reach it through the Senior HelpLine "
                "(press 4, &ldquo;other services&rdquo;) or "
                "Aging.HCOProgram@illinois.gov. "
                '<a href="/guides/illinois-care-facility-complaint/">How to file '
                "a complaint about an Illinois care facility</a> covers the routes "
                "in more detail.</p>"
            ]),
            ("Your parent needs help to keep living at home", [
                "<p>The Department on Aging&rsquo;s Community Care Program helps "
                "older adults who might otherwise need nursing home care to stay "
                "at home, with care coordination, adult day services, in-home "
                "services, emergency home response and an automated medication "
                "dispenser service. The Department lists these eligibility rules: "
                "60 or older; living in Illinois; a U.S. citizen or an eligible "
                "non-citizen; non-exempt assets of $17,500 or less (the home, car "
                "and personal furnishings are exempt); an assessed need for "
                "long-term care, measured by the Determination of Need assessment; "
                "and applying for Medicaid and enrolling if eligible.</p>",
                "<p>The program is coordinated locally by Care Coordination Units; "
                "the Department&rsquo;s map tool finds yours, and the Senior "
                "HelpLine can connect you. "
                '<a href="/guides/illinois-community-care-program/">The Community '
                "Care Program guide</a> covers the rest.</p>"
            ]),
            ("Lower costs: Benefit Access", [
                "<p>The Benefit Access Program gives two benefits: a licence plate "
                "discount and free rides on public transit. The Department on Aging "
                "lists who can apply: someone 65 or older before 1 January of the "
                "current year, someone turning 65 this year, or someone 16 or older "
                "before 1 January who qualifies as disabled; all must live in Illinois. Total gross income "
                "for the last closed tax year must be less than $33,562 for one "
                "person, $44,533 for two and $55,500 for three; a married parent "
                "living with a spouse on 31 December of last year includes the "
                "spouse&rsquo;s income. Applications are made online: &ldquo;Paper "
                "applications are not available.&rdquo; For help applying, the "
                "Department names a local Senior Health Assistance Program site or "
                "Area Agency on Aging, or 1-800-252-8966 (have the Social Security "
                "number ready). "
                '<a href="/guides/illinois-benefit-access-program/">The Benefit '
                "Access guide</a> explains how the household is counted.</p>"
            ]),
            ("Help for you, the caregiver", [
                "<p>The Department on Aging lists a Family and Caregiver Resource "
                "Center for each area. For all of suburban Cook County it gives "
                'AgeOptions, Oak Park, <a href="tel:+17083830258">708-383-0258</a>; '
                "for Evanston and Niles Townships, North Shore Senior Center "
                '&ndash; Niles, <a href="tel:+18478643721">847-864-3721</a>; and '
                "for the City of Chicago, the Chicago Department of Family and "
                'Support Services, <a href="tel:+13127444016">312-744-4016</a>. '
                "Its pages list the centres for the rest of the state. "
                '<a href="/guides/illinois-family-caregiver-support-program/">The '
                "Illinois family caregiver support guide</a> explains the "
                "programme.</p>"
            ]),
            ("If your parent lives in Evanston", [
                "<p>Evanston has its own senior services division and its own "
                "long-term care ombudsman; this site&rsquo;s guide library has a "
                "separate page for the City&rsquo;s offices, alongside these "
                "statewide lines. Which kind of care your "
                "parent needs is a separate question; the "
                '<a href="/">six-question assessment</a> is a place to start.</p>'
            ]),
        ],
    },

    {
        "slug": "illinois-medicaid-redetermination-renewal",
        "bridge": ("Renewing Medicaid is a different task from qualifying for it "
                   "the first time, and it comes around again at least once a year "
                   "whether or not anything in your parent's situation has changed."),
        "reviewed": "2026-12-09",
        "title": "How to Renew Illinois Medicaid for a Nursing Home, Supportive Living or Home Care Parent",
        "h1": "How to renew Illinois Medicaid for long-term care, and what happens if you miss it",
        "desc": ("Illinois Medicaid has to be renewed every year through a process "
                 "HFS calls &ldquo;redetermination.&rdquo; Here is how the renewal "
                 "works for a parent in a nursing home, Supportive Living or on a "
                 "home care waiver, what happens if the form is missed, and how a "
                 "family member can be set up to handle it."),
        "intent": "paying for care",
        "answer": ("Illinois Medicaid is not a one-time approval. Illinois HFS "
                   "says plainly: &ldquo;You will need to renew your Medicaid "
                   "every year through a process called a redetermination.&rdquo; "
                   "HFS sends one of two forms &mdash; an automatic-renewal notice "
                   "that needs no action if the information on it is correct, or a "
                   "notice that asks you to supply missing information and return "
                   "it by a stated date. You can renew online through "
                   "<strong>Manage My Case</strong> at ABE.Illinois.gov, and a "
                   "family member can be set up as the resident&rsquo;s "
                   "<strong>Approved Representative</strong> so they can see the "
                   "case and handle the renewal directly."),
        "sources": srcs("hfs_renewingmymedicaid", "hfs_staying_system",
                        "hfs_ltc_renewal_notice", "hfs_guide_faqs", "hfs_hr1_notices",
                        "hfs_reinstatement_2023"),
        "body": [
            ("Renewal happens every year, and HFS calls it a redetermination", [
                "<p>Getting approved for Illinois Medicaid is not the end of the "
                "paperwork. Illinois HFS states it directly in its Medicaid "
                "customer guide: &ldquo;You will need to renew your Medicaid "
                "every year through a process called a redetermination.&rdquo; "
                "HFS&rsquo;s guide does not treat nursing home, Supportive Living "
                "and home care waiver cases differently. It separates cases by "
                "the benefits your parent gets.</p>",
                "<p>If your parent has only medical benefits (no SNAP or cash "
                "assistance), HFS says that &ldquo;Once a year, or if your "
                "Medicaid coverage group changes, you will get a redetermination "
                "form in the mail from the Illinois Medicaid Redetermination "
                "Project (IMRP)&rdquo;. If your parent also gets SNAP (food "
                "stamps) or cash assistance, HFS says instead: &ldquo;Every six "
                "months you will get a redetermination letter in the mail from "
                "the Department of Human Services (DHS) for all of your "
                "benefits, including Medicaid.&rdquo;</p>",
                "<p>For long-term care customers, the 2023 HFS notice described "
                "below gives the timing: &ldquo;Medicaid customers will get their "
                "renewal forms one month before they are due. All renewals are "
                "due by the first day of the following month.&rdquo;</p>",
            ]),
            ("Two different forms, and only one of them needs a reply", [
                "<p>For long-term care specifically, HFS sends one of two forms, "
                "and a 2023 HFS provider notice addressed to nursing facilities, "
                "ICF/IID facilities, the Supportive Living Program, MC/DD and "
                "SMHRF providers spells out the difference. The first is the "
                "&ldquo;Medical Benefits Redetermination Notice&rdquo; &mdash; "
                "what the notice calls Form A. HFS has already verified enough "
                "information to renew your parent&rsquo;s case automatically, and "
                "the form only needs a response if something on it is wrong.</p>",
                "<p>The second is the &ldquo;Medical Benefits: Time to Renew "
                "Notice&rdquo; &mdash; Form B. This one means HFS could not renew "
                "the case automatically and needs more information from you, and "
                "it <strong>does</strong> have to be completed and returned.</p>",
                "<p>Read whichever letter arrives carefully before assuming which "
                "kind it is. Form A goes back only if something on it is wrong. "
                "Form B has to be completed and returned, and not returning it "
                "can end your parent&rsquo;s coverage (see below).</p>",
            ]),
            ("How to actually renew it", [
                "<p>HFS points customers first to <strong>Manage My Case</strong> "
                "at ABE.Illinois.gov, where a renewal button appears on the first "
                "business day of the month before the renewal is due. For a "
                "Medicaid-only case (no SNAP or cash assistance), HFS gives three "
                "ways to return the redetermination form and proof: scan and "
                "upload it at <strong>www.medredes.hfs.illinois.gov</strong>; fax "
                "it to <strong>1-866-661-7025</strong>, keeping the fax "
                "confirmation; or mail it to <strong>Illinois Redetermination "
                "Project, PO Box 1242, Chicago, IL 60690</strong>. If your parent "
                "also gets SNAP or cash assistance, return it to the DHS address "
                "printed on the letter instead. Write your parent&rsquo;s name "
                "and case number on every page, and never send original "
                "documents &mdash; copies only.</p>",
                "<p>If the nursing facility or Supportive Living provider is the "
                "approved representative on your parent&rsquo;s case, the 2023 "
                "notice says &ldquo;Providers may return renewal forms through "
                "the ABE Partner Portal or the Central Scanning Unit&rdquo;, so "
                "ask the business office whether it is on file and whether it "
                "will return the form.</p>",
                "<p>For questions about a Medicaid-only renewal, or to check its "
                "status, HFS lists <strong>1-866-255-5437</strong> "
                "(TTY 1-877-204-1012); if your parent also gets SNAP or cash "
                "assistance, HFS says to check the status with the DHS helpline "
                "at <strong>1-800-843-6154</strong>. HFS also says that if you only have "
                "Medicaid, you should not take your information to the local DHS "
                "office. The 2023 notice tells long-term care providers to look up "
                "a resident&rsquo;s renewal due date in the state&rsquo;s MEDI "
                "system, and gives providers the Bureau of Long Term Care, "
                "844-528-8444, for questions about the notice. That is a line for "
                "providers, not a family helpline.</p>",
            ]),
            ("What happens if the renewal is missed", [
                "<p>HFS does not soften this. Its own customer guide says that if "
                "the required letter and proof are not sent back, &ldquo;your "
                "redetermination may be denied and you will lose your "
                "benefits.&rdquo; For a medical-only case specifically, HFS "
                "separately says &ldquo;If the letter is not completed and "
                "returned with any necessary proof, you may lose your medical "
                "benefits&rdquo;. For a parent whose Medicaid is paying a nursing "
                "home or Supportive Living bill, a lapse is not an abstract "
                "risk &mdash; it can mean the facility is no longer being paid "
                "for that resident&rsquo;s care.</p>",
                "<p>An HFS provider notice from August 2023, written as renewals "
                "restarted after the pandemic, describes &ldquo;a reinstatement "
                "period of 90 days from the date they lose coverage&rdquo;, "
                "during which a customer who sends in the redetermination or "
                "verifications can be reinstated &ldquo;if eligible, with no loss "
                "in coverage&rdquo;. This guide did not find a current HFS page "
                "confirming that this window still applies. If your "
                "parent&rsquo;s Medicaid lapses, return the renewal at once, call "
                "HFS at 1-866-255-5437 (or, if your parent also gets SNAP or cash "
                "assistance, the DHS helpline at 1-800-843-6154) to ask whether "
                "the case can be reinstated, "
                "and tell the facility&rsquo;s business office.</p>",
            ]),
            ("Who can renew it for your parent", [
                "<p>A family member does not have to wait for a crisis to get "
                "access to a parent&rsquo;s Medicaid case. HFS&rsquo;s own "
                "Medicaid Guide FAQ describes the <strong>Approved "
                "Representative</strong> &mdash; a role assigned with a signed "
                "consent form. If an Approved Representative or a guardian has "
                "been assigned to the case and the form is on file, HFS says, "
                "&ldquo;that individual will be able to create their own ABE MMC "
                "account and link it to the customer&rsquo;s case.&rdquo; Once "
                "linked, the representative can see the case in Manage My Case "
                "and handle a renewal directly, rather than relying on paperwork "
                "reaching your parent at the right time.</p>",
                "<p>A family member who has a separate Manage My Case account of "
                "their own linked to the parent&rsquo;s case, without an Approved "
                "Representative or guardian form on file, should know about a "
                "change: &ldquo;Beginning October 30, 2026, only one ABE MMC "
                "account will be allowed per household.&rdquo; Where more than one "
                "account is linked to a case, HFS says it will keep the one with "
                "the most recent login activity and unlink and disable the "
                "others. An Approved Representative or guardian with the form on "
                "file can still create their own linked account.</p>",
                "<p>HFS says a case can have more than one Approved "
                "Representative, and a customer can ask to have a representative "
                "removed &ldquo;at any time&rdquo;, either in Manage My Case "
                "(Report My Changes) or by submitting a new Approved "
                "Representative Consent Form (IL 444-2998) asking for "
                "cancellation. Separately, the 2023 long-term care renewal notice "
                "also lets the nursing facility or Supportive Living provider "
                "itself act as an approved representative on file, which is why "
                "HFS tells those providers to keep the address on the case "
                "current.</p>",
                "<p>This guide did not find an HFS page describing a specific "
                "intake step for a family member who is not already an Approved "
                "Representative and whose parent can no longer complete that "
                "paperwork themselves &mdash; for example, because of advanced "
                "dementia. Ask HFS what the case needs in that situation, and see "
                '<a href="/guides/illinois-power-of-attorney-for-property/">who '
                "can pay your parent&rsquo;s bills and sign for money matters</a> "
                "if no Approved Representative is on file yet.</p>",
            ]),
            ("A new federal rule, and who it does not appear to touch", [
                "<p>HFS&rsquo;s notice to people enrolled in Medicaid as an "
                "&ldquo;ACA Adult&rdquo; under a new federal law it calls "
                "&ldquo;HR 1&rdquo; says that, after their first redetermination in 2027, "
                "&ldquo;your case will be reviewed for eligibility every 6 months "
                "instead of every 12 months now&rdquo;. Read that page carefully, "
                "though, before assuming it applies to your parent&rsquo;s "
                "long-term care case.</p>",
                "<p>HFS limits that page explicitly to people &ldquo;enrolled in "
                "Medicaid as an &lsquo;ACA Adult,&rsquo;&rdquo; which it defines "
                "as someone aged 19&ndash;64 with no related child under 18 at "
                "home and, critically, someone who is &ldquo;not receiving (or "
                "entitled to) Medicare Part A or Part B.&rdquo; Most parents whose "
                "Medicaid pays for a nursing home, Supportive Living placement or "
                "a home care waiver are 65 or older and already have Medicare, "
                "which puts them outside the group this particular page "
                "describes. The page itself says nothing about nursing homes, "
                "Supportive Living or home and community-based waivers one way or "
                "the other, so this guide is not claiming the standard "
                "redetermination above has changed for that group &mdash; only "
                "that the 6-month change it found documented is scoped to a "
                "different population. Ask HFS which cycle applies to your "
                "parent&rsquo;s case.</p>",
            ]),
            ("Where to go from here", [
                "<p>If you have not yet worked through how Illinois Medicaid pays "
                "for long-term care in the first place, start with "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care, and what spend-down "
                "means</a>. If the Medicaid application itself is still pending "
                "while your parent is already in a nursing home, see "
                '<a href="/guides/illinois-medicaid-pending-nursing-home/">what '
                "happens while a Medicaid application is pending</a>.</p>",
                "<p>If the real question underneath this one is what kind of "
                "care your parent needs in the first place, rather than how to "
                "keep paying for the care they already have, the "
                '<a href="/">free six-question assessment</a> on this site asks '
                "for no name, no email and no phone number to see your "
                "results.</p>",
            ]),
        ],
    },

    {
        "slug": "family-meeting-parent-care-siblings-illinois",
        "bridge": ("A family meeting can settle who does what, but it cannot "
                   "tell you what level of care your parent actually needs; that "
                   "is worth knowing before everyone sits down."),
        "reviewed": "2026-12-11",
        "title": "Siblings Disagree About a Parent's Care: Holding a Family Meeting in Illinois",
        "h1": "Brothers and sisters disagree about a parent&rsquo;s care: how to hold the family meeting in Illinois",
        "desc": ("When the family is together for the holidays and not everyone "
                 "agrees about a parent&rsquo;s care, a planned meeting helps. "
                 "What to settle first, the Illinois papers that decide who can "
                 "speak and sign, how a sibling in another state can help, and "
                 "the free state lines to call."),
        "intent": "siblings disagree about a parent's care / family meeting about an elderly parent",
        "answer": ("Start with what your parent wants, then settle three things "
                   "in writing: what help your parent needs now, who has the "
                   "legal authority to speak and sign for them, and which of you "
                   "does which task by which date. In Illinois each adult has the "
                   "right to name an agent for health care and an agent for "
                   "property, and 1-800-MEDICARE will not discuss your parent with "
                   "you without your parent&rsquo;s written permission. The Illinois "
                   "Department on Aging Senior HelpLine, <strong>1-800-252-8966</strong>, "
                   "and the Caregiver Resource Center near your parent&rsquo;s home "
                   "help families, including relatives who live in another state."),
        "sources": srcs("gac_faq", "ilaging_adv_directives", "cms_10106",
                        "idoa_caregiver", "idoa_helpline", "va_pgcss"),
        "body": [
            ("Start with what your parent wants", [
                "<p>The decision is your parent&rsquo;s for as long as they can "
                "make it. Illinois law, as the Illinois Department on Aging "
                "summarises it, gives every adult the right to choose who "
                "decides for them later: &ldquo;In Illinois, each individual has "
                "the right to appoint an agent to make personal and health care "
                "decisions for the individual.&rdquo; If your parent can take part, "
                "invite them to the meeting, or ask them beforehand what they "
                "want and say it first when the meeting begins.</p>",
                "<p>The Illinois Guardianship and Advocacy Commission puts the "
                "goal of a family meeting plainly, in its answer on the "
                "alternatives to guardianship: &ldquo;Competent medical and legal "
                "professionals, social workers, caretakers, family and friends "
                "should consult and agree on a suitable course of action "
                "whenever possible.&rdquo;</p>",
            ]),
            ("Bring what each of you has seen, not only impressions", [
                "<p>Brothers and sisters may each have seen something different: "
                "the one who lives nearby sees ordinary weeks, the one who flew "
                "in sees a few days. Before the meeting, ask "
                "each person to write down what they have seen themselves: "
                "falls, missed medicines, unpaid bills, unopened mail, weight "
                "lost, a change in driving. If you noticed changes during this "
                "visit, <a href=\"/guides/noticed-changes-in-parent-holiday-visit/\">"
                "what to do after you notice changes in a parent during a holiday "
                "visit</a> lists the first steps, including the doctor&rsquo;s "
                "visit to book.</p>",
                "<p>Keep the meeting to a few questions you can actually settle: "
                "what help your parent needs now, how it will be paid for, who "
                "can sign, and who does what next. Leave older arguments for "
                "another day.</p>",
            ]),
            ("Check the papers: who can speak and sign for your parent", [
                "<p>It helps to know first who already has authority. In Illinois there are two separate powers of "
                "attorney. The Department on Aging describes the second one in "
                "the same words as the first: &ldquo;In Illinois, each individual "
                "has the right to appoint an agent to make property and "
                "financial decisions for the individual.&rdquo; Find out whether "
                "your parent has signed either, who is named, and where the "
                "originals are. See <a href=\"/guides/illinois-advance-directive-power-of-attorney/\">"
                "the guide to Illinois advance directives and the power of "
                "attorney for health care</a> and <a href=\"/guides/illinois-power-of-attorney-for-property/\">"
                "the guide to the power of attorney for property</a>.</p>",
                "<p>1-800-MEDICARE needs your parent&rsquo;s permission in "
                "writing. The permission form CMS-10106 says: &ldquo;By law, you "
                "must give 1-800-MEDICARE permission in writing before "
                "1-800-MEDICARE can share any information with someone other "
                "than you.&rdquo; The form covers 1-800-MEDICARE only; it does not "
                "say whether a Medicare Advantage or drug plan accepts it, so if "
                "your parent is in one, call the number on the plan card and ask "
                "what it needs. If the sibling who will make the calls is not yet "
                "named, your parent can sign that form while you are all "
                "together. If your parent can no longer sign and one of you holds "
                "a power of attorney, the form has a box for that: &ldquo;Check "
                "here if you&rsquo;re signing as a personal representative and "
                "complete the fields below. Attach a copy of the paperwork that "
                "shows you can act for the person (like a Power of "
                "Attorney).&rdquo; "
                "<a href=\"/guides/call-medicare-for-parent-authorization/\">how "
                "to call Medicare for a parent</a> explains how it is "
                "sent.</p>",
            ]),
            ("Share the work, including from another state", [
                "<p>A sibling who lives far away can still take real tasks: the "
                "calls, the paperwork, the bills, the research. The Illinois "
                "Department on Aging answers that question directly. Asked "
                "&ldquo;How can I get services for an older relative if I do not "
                "live in Illinois?&rdquo;, it says: &ldquo;Contact a Caregiver "
                "Resource Center located near your relative's home and inquire "
                "about services. You may also contact the Illinois Department on "
                "Aging Senior HelpLine or a national information and assistance "
                "service.&rdquo;</p>",
                "<p>The Senior HelpLine is <strong>1-800-252-8966</strong>, "
                "&ldquo;Monday through Friday, from 8:30 a.m. to 5:00 p.m.&rdquo; "
                "The Department says its staff can &ldquo;help you locate services "
                "in your community, evaluate your needs and answer your "
                "questions, connect you with local care coordination services, "
                "and provide helpful information, assistance, and "
                "literature.&rdquo;</p>",
                "<p>If your parent is a veteran enrolled in VA health care, VA "
                "has a support program for the people who give them personal "
                "care: help with health and well-being, with everyday needs like "
                "feeding, bathing and dressing, or with safety at home. A sibling "
                "who only handles calls or paperwork may not qualify. On its "
                "Program of General Caregiver Support Services page VA notes: "
                "&ldquo;You don&rsquo;t need to be a relative or live with the "
                "Veteran to be considered a general caregiver.&rdquo; If your "
                "parent is not enrolled yet, VA says: &ldquo;The Veteran must apply "
                "for VA healthcare benefits first.&rdquo; VA also says: &ldquo;The "
                "Veteran must agree to receive care from you and have you listed "
                "as their caregiver in their health care record.&rdquo; See <a href=\"/guides/va-caregiver-support-program/\">"
                "the guide to VA caregiver support</a>.</p>",
                "<p>Before everyone leaves, write the plan down in a few lines: "
                "each task, the person who owns it and the date it is due, and "
                "send it to everyone, including anyone who could not come.</p>",
            ]),
            ("If you still cannot agree", [
                "<p>The person caring day to day can ask for help too. The "
                "Department on Aging&rsquo;s Family Caregiver Support Program is "
                "there, among other things, &ldquo;To lead family caregivers to "
                "individual counseling, support groups or caregiver training&rdquo; "
                "and &ldquo;To lead family caregivers to respite care to enable "
                "them to be temporarily relieved from their caregiving "
                "responsibilities&rdquo;. <a href=\"/guides/illinois-family-caregiver-support-program/\">"
                "The guide to the Illinois Family Caregiver Support Program</a> "
                "explains how to start.</p>",
                "<p>Going to court is the last step, not the first. The "
                "Guardianship and Advocacy Commission says: &ldquo;Guardianship "
                "can be the most restrictive alternative available to a person "
                "in need of personal or financial assistance.&rdquo; and "
                "&ldquo;All possible alternatives should be explored before "
                "instituting guardianship proceedings.&rdquo; Among those "
                "alternatives, for help with money and with daily life at home, "
                "the Commission lists: "
                "&ldquo;The use of representative or protective payee ships, "
                "financial counseling and bill paying assistance programs, living "
                "trusts, homemaker and other in-home support programs, and other "
                "advocacy services may avoid the need for guardianship.&rdquo; For "
                "health care decisions, if your parent can no longer decide and "
                "signed no power of attorney or living will, the Commission "
                "describes the Illinois Health Care Surrogate Act: &ldquo;Under "
                "this law, a parent, spouse, child, sibling, relative, or friend "
                "of a person who lacks capacity to consent or refuse medical "
                "decisions, can act as a substitute decision maker.&rdquo; It adds "
                "that the process &ldquo;may be invoked where no guardian has been "
                "appointed, and no power of attorney or living will has been "
                "executed.&rdquo; If your parent is "
                "not safe at home and refuses help, read <a href=\"/guides/illinois-parent-refuses-to-move-guardianship/\">"
                "what Illinois families can do when a parent refuses to "
                "move</a>.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>If the meeting turns to whether your parent should get more "
                "help at home or move, <a href=\"/guides/home-care-or-assisted-living-illinois/\">"
                "home care or assisted living in Illinois</a> compares the two, "
                "and <a href=\"/guides/levels-of-senior-care-explained/\">the "
                "levels of senior care explained</a> sets out what each kind of "
                "care is. If you plan to visit communities while everyone is in "
                "town, <a href=\"/guides/assisted-living-quote-checklist-illinois/\">"
                "the assisted living quote checklist</a> lists what to ask for in "
                "writing.</p>",
                "<p>If the question underneath the disagreement is what kind of "
                "care your parent needs, the <a href=\"/\">free six-question "
                "assessment</a> on this site asks for no name, no email and no "
                "phone number to see your results, and you can go through it "
                "together.</p>",
            ]),
        ],
    },
    {
        "slug": "parent-limited-english-interpreter-illinois",
        "bridge": ("Knowing how to get an interpreter does not tell you what "
                   "kind of care your parent needs, and that question is worth "
                   "settling before you compare places."),
        "reviewed": "2026-12-12",
        "title": "When a Parent Speaks Little English: Interpreters and Language Help in Illinois Senior Care",
        "h1": "When a parent speaks little English: interpreters and language help in Illinois senior care",
        "desc": ("What Illinois asks of hospitals and other health facilities "
                 "for patients with limited English, the free Medicare "
                 "interpreter line, what a nursing home must explain in your "
                 "parent&rsquo;s language, and what to ask an assisted living "
                 "community on a tour."),
        "intent": "elderly parent limited English interpreter nursing home assisted living Illinois",
        "answer": ("Illinois has a Language Assistance Services Act. The state&rsquo;s "
                   "Health Care Report Card says health facilities must adopt a "
                   "policy for providing language help, with procedures for an "
                   "interpreter where people with limited or no English make up "
                   "at least five percent of the patients the facility serves "
                   "each year, and must post notices about it. Medicare offers an "
                   "interpreter through 1-800-MEDICARE 24 hours a day, 7 days a "
                   "week, except some federal holidays, and a nursing home must "
                   "explain a resident&rsquo;s rights in writing in a language the "
                   "resident understands. The Report Card&rsquo;s summary does not "
                   "say whether an assisted living community counts as a health "
                   "facility, so on a tour ask the community directly how it "
                   "will speak with your parent every day."),
        "sources": srcs("report_card_laws", "medicare_other_languages",
                        "medicare_your_rights", "idoa_language_access", "idph_ccr"),
        "body": [
            ("What Illinois asks of health facilities", [
                "<p>The Illinois Health Care Report Card, run by the state, "
                "summarises the Language Assistance Services Act. It says the "
                "law &ldquo;was passed to ensure access to health care "
                "information and services for limited-English-speaking, "
                "non-English-speaking and deaf patients whose primary language "
                "is sign language.&rdquo;</p>",
                "<p>Among the things it says health facilities are required to "
                "do: &ldquo;Adopt and review annually a policy for providing "
                "language assistance services to patients with language or "
                "communication barriers.&rdquo; The summary adds that &ldquo;The "
                "policy shall include procedures for providing an interpreter "
                "where limited-English-speaking or non-English-speaking "
                "individuals constitute at least five percent of the patients "
                "served annually by the health facility.&rdquo; Every health facility "
                "needs the policy; the summary ties the interpreter procedures "
                "to the share of its patients who speak limited or no English, "
                "counted together, not language by language.</p>",
                "<p>The summary also says health facilities are required to "
                "&ldquo;Use interpreters that are fluent in English and the "
                "necessary language of the patient and can accurately speak, "
                "read, and readily interpret the necessary second language.&rdquo; "
                "You can ask for such an interpreter rather than relying on a "
                "relative. Among the steps it lists as optional (a facility "
                "&ldquo;may&rdquo; do them), one is to &ldquo;Record the "
                "patient's primary language and dialect on the patient's medical "
                "chart, hospital bracelet, bedside notice, or nursing card&rdquo;; "
                "you can ask the facility to do it.</p>",
                "<p>Facilities must also &ldquo;Post notices that advise patients "
                "about the availability of interpreters, the languages offered, "
                "the procedure for obtaining an interpreter, and a contact number "
                "to submit any complaints concerning interpreter services.&rdquo; "
                "The Report Card says those notices go &ldquo;in the emergency "
                "room, the admitting area, the facility entrance, and the "
                "outpatient area.&rdquo; Look for them on the way in, and ask at "
                "the desk for an interpreter before a conversation about "
                "treatment or discharge starts.</p>",
                "<p>The Report Card&rsquo;s summary does not list which kinds of "
                "facility count as health facilities and does not mention "
                "assisted living. Do not assume an assisted living community "
                "is bound by it; ask, as set out below.</p>",
            ]),
            ("Medicare: an interpreter on the phone", [
                "<p>Medicare.gov says: &ldquo;Call 1-800-MEDICARE (1-800-633-4227) "
                "and ask for an interpreter, 24 hours a day, 7 days a week "
                "(except some federal holidays).&rdquo; It adds: &ldquo;TTY users "
                "can call 1-877-486-2048.&rdquo; and &ldquo;You have the right to "
                "get materials from Medicare in languages other than "
                "English.&rdquo;</p>",
                "<p>Medicare&rsquo;s list of the rights of people with Medicare "
                "includes &ldquo;Medicare information and health care services in "
                "a language you understand.&rdquo; If your parent is in a Medicare "
                "Advantage or drug plan, Medicare.gov says: &ldquo;If you need "
                "plan information in a language other than English, or in an "
                "accessible format, contact your plan.&rdquo; Use the number on "
                "the plan card.</p>",
                "<p>Before 1-800-MEDICARE will discuss your parent&rsquo;s "
                "account with you, it needs your parent&rsquo;s permission; "
                "<a href=\"/guides/call-medicare-for-parent-authorization/\">how to "
                "call Medicare for a parent</a> explains the form.</p>",
            ]),
            ("In a nursing home", [
                "<p>For a parent in a nursing home, Medicare.gov describes the "
                "federal rights of residents and says: &ldquo;The nursing home "
                "must tell you about these rights and explain them in writing in "
                "a language you understand&rdquo;. It says this &ldquo;must be "
                "done before or at the time you're admitted, as well as during "
                "your stay.&rdquo; Medicare.gov adds: &ldquo;You must acknowledge in "
                "writing that you got this information.&rdquo; If your parent is handed admission papers in "
                "English only, ask for the explanation in their language before "
                "anything is signed. <a href=\"/guides/illinois-nursing-home-resident-rights/\">"
                "Nursing home resident rights in Illinois</a> covers the other "
                "rights.</p>",
            ]),
            ("State help in your parent&rsquo;s language", [
                "<p>The Illinois Department on Aging says it &ldquo;provides "
                "language assistance services to older adults and their "
                "families&rdquo; and that &ldquo;Language assistance services may "
                "be accessed through the Senior HelpLine at 1-800-252-8966, "
                "Monday through Friday from 8:30 to 5:00 pm.&rdquo;</p>",
                "<p>If you believe a hospital or other health facility has not "
                "followed the language law, the Report Card says a complaint "
                "may be made to the Illinois Department of Public Health "
                "&ldquo;by calling the hotline at 800-252-4343 during regular "
                "business hours&rdquo;, or by email to dph.ccr@illinois.gov. "
                "IDPH&rsquo;s complaints page lists the same hotline, Monday to "
                "Friday, 8:30 a.m. to 4:30 p.m. <a href=\"/guides/illinois-care-facility-complaint/\">"
                "How to make a complaint about a care facility in Illinois</a> "
                "explains the rest of the process.</p>",
            ]),
            ("On an assisted living tour: what to ask", [
                "<p>Because the summary above does not say that assisted living "
                "is covered, the community&rsquo;s own answers matter most. Ask "
                "them on the tour and ask for the answers in writing:</p>"
                "<ul>"
                "<li>Which staff speak your parent&rsquo;s language, in which "
                "roles, and on which shifts, including nights and weekends?</li>"
                "<li>How will staff explain medicines, care changes and "
                "emergencies to your parent when no one who speaks the language "
                "is on duty?</li>"
                "<li>Are the contract, the service plan and the house rules "
                "available in your parent&rsquo;s language, and if not, who "
                "will go through them with your parent?</li>"
                "<li>How does the community arrange an interpreter for "
                "doctors&rsquo; visits and care-plan meetings, and who pays?</li>"
                "<li>Are there other residents, activities, meals or religious "
                "services in your parent&rsquo;s language?</li>"
                "</ul>",
                "<p><a href=\"/guides/assisted-living-quote-checklist-illinois/\">"
                "The assisted living quote checklist</a> lists the costs to ask "
                "for in writing at the same visit.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>If you are still deciding what kind of place your parent "
                "needs, <a href=\"/guides/levels-of-senior-care-explained/\">the "
                "levels of senior care explained</a> sets out what each kind of "
                "care is. The <a href=\"/\">free six-question assessment</a> on "
                "this site asks for no name, no email and no phone number to "
                "see your results.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-medicaid-prepaid-funeral",
        "bridge": ("Settling the funeral money is one part of a Medicaid "
                   "application; the larger question is what kind of care your "
                   "parent needs now and where it is best given."),
        "reviewed": "2026-12-12",
        "title": "Can We Prepay a Parent's Funeral Before Illinois Medicaid? Prepaid Funeral and Burial Contracts",
        "h1": "Can we prepay a parent&rsquo;s funeral before Illinois Medicaid pays for long-term care?",
        "desc": ("How Illinois Medicaid treats a prepaid funeral or burial "
                 "contract when it decides whether a parent qualifies for "
                 "long-term care: the cap on cash-funded contracts, burial "
                 "space, contracts funded by life insurance, what the contract "
                 "must say, and why the month you buy it matters."),
        "intent": "illinois medicaid prepaid funeral burial contract exempt irrevocable nursing home",
        "answer": ("Yes, within limits. Under the long-term care rules the "
                   "Illinois Department of Healthcare and Family Services (HFS) "
                   "changed in 2012, an irrevocable prepaid funeral and burial "
                   "contract funded with cash is exempt up to a dollar cap, with no "
                   "cap on items related to the burial space, and no limit was "
                   "placed on one funded by the irrevocable assignment of a life "
                   "insurance policy; either kind must name the State as the "
                   "remainder beneficiary, up to the amount of medical assistance "
                   "paid, and list the goods and services and their price. "
                   "HFS&rsquo;s page gives the 2012 rule, not today&rsquo;s, so ask "
                   "the caseworker at the local Department of Human Services office "
                   "handling the application for the cap and the life-insurance "
                   "conditions in use now. If the contract is bought during the three months "
                   "before the application, HFS counts it as exempt only from the "
                   "month it was bought."),
        "sources": srcs("hfs_ltc_rule_changes", "hfs_ltss_ltc", "hfs_3195_form", "hfs_estate_guide"),
        "body": [
            ("What HFS says about prepaid funeral and burial contracts", [
                "<p>HFS keeps a page listing the changes it made to its rules "
                "on who qualifies for long-term care paid by Illinois Medicaid. "
                "Its long-term care page dates those changes: &ldquo;Additional "
                "changes took effect July 1, 2012 as a result of the Saving "
                "Medicaid and Resources Together (SMART) Act&rdquo;. Under the "
                "heading &ldquo;Funeral and Burial&rdquo;, the page of changes gives "
                "what it calls the current rule, meaning the rule as changed "
                "then:</p>",
                "<ul>"
                "<li>&ldquo;Irrevocable prepaid funeral burial contracts funded "
                "with cash are exempt up to $5874, except there is no cap on the "
                "purchase of items related to the burial space.&rdquo;</li>"
                "<li>&ldquo;No limits are placed on prepaid funeral burial "
                "contracts funded by the irrevocable assignment of life "
                "insurance.&rdquo;</li>"
                "<li>&ldquo;To be exempt, either type of contract must name the "
                "State as the remainder beneficiary (up to the amount of medical "
                "assistance paid) and specify the goods and services to be "
                "provided and their price.&rdquo;</li>"
                "</ul>",
                "<p>&ldquo;Exempt&rdquo; here means the money in the contract is "
                "not counted as an asset your parent could use to pay for their "
                "own care. The same page says the previous rule had a cap of "
                "$10,000 that covered contracts funded with cash or with life "
                "insurance alike.</p>",
                "<p>Treat the $5874 cap and the life-insurance sentence as the "
                "2012 rule, not as today&rsquo;s figures: the amount and conditions "
                "in use now are not on the pages this guide cites, so it does "
                "not state them. The page also describes irrevocable contracts "
                "only and says nothing about a contract that can still be "
                "cancelled. HFS&rsquo;s long-term care page says: &ldquo;Applicants "
                "apply through the local DHS Family Community Resource Center "
                "(FCRC).&rdquo; Before your parent signs, ask the caseworker there "
                "what cap applies this year, what conditions apply to a life "
                "insurance policy assigned to a funeral home, and how a contract "
                "that can be cancelled would be counted.</p>",
            ]),
            ("Why the month you buy it matters", [
                "<p>HFS also decides eligibility for the three months before the "
                "month of application. Its page explains that it used "
                "to ignore money spent on legal fees or prepaid funeral and "
                "burial contracts in all three of those months, whenever in that "
                "period it was spent. Under the current rule: &ldquo;Exemptions "
                "for allowable expenditures will be recognized only for the month "
                "in which they are made.&rdquo;</p>",
                "<p>HFS gives an example: if the earlier months are January to "
                "March and $5,000 is spent in March on a funeral and burial "
                "contract, that money still counted as available to pay for "
                "care in January, and the person would not qualify for "
                "HFS-paid long-term care for January. If you are hoping Medicaid "
                "will cover those earlier months, buying the contract late does "
                "not reach back to them.</p>",
            ]),
            ("Paying with a life insurance policy", [
                "<p>The way to fund a contract with life insurance is to sign "
                "the policy&rsquo;s benefits over to a funeral home for good. "
                "HFS publishes a form for this, HFS 3195, &ldquo;Irrevocable "
                "Assignment of Benefits of Life Insurance Policy&rdquo;. On it "
                "the owner assigns the policy&rsquo;s benefits to a funeral home "
                "to fund a pre-need burial contract, and gives up, "
                "among other rights, &ldquo;The right to surrender the policy and "
                "receive the cash surrender value of the policy.&rdquo; and "
                "&ldquo;The right to obtain a policy loan.&rdquo;</p>",
                "<p>The form also says that if the insured person received "
                "medical assistance from HFS, any policy money left after the "
                "funeral home is paid for the funeral goods and services goes "
                "to HFS, up to what was spent on that person&rsquo;s medical "
                "services. The form lets the owner change which licensed funeral "
                "home is named, and says the assignment cannot be cancelled, "
                "though the owner keeps the right to cancel the policy itself "
                "within the examination period the policy provides. "
                "<a href=\"/guides/life-insurance-pay-for-assisted-living-illinois/\">"
                "Using life insurance to pay for assisted living</a> covers the "
                "other things a family can do with a policy.</p>",
            ]),
            ("After your parent dies: the funeral is paid before the state", [
                "<p>Illinois can claim money back from the estate of a person "
                "Medicaid paid for. HFS&rsquo;s guide to estate recovery says: "
                "&ldquo;If the estate has debts, such as funeral costs, legal "
                "costs, or a home mortgage, those costs are paid before an estate "
                "recovery claim is paid.&rdquo; The same guide says the state will "
                "not ask for money back when &ldquo;There is a spouse who is still "
                "alive.&rdquo; "
                "<a href=\"/guides/illinois-medicaid-estate-recovery/\">Will "
                "Illinois take my parent&rsquo;s house after Medicaid pays for "
                "care?</a> explains what the state can and cannot reach.</p>",
            ]),
            ("Before you sign: questions to settle", [
                "<ul>"
                "<li>Is the contract irrevocable, and does it name the State as "
                "the remainder beneficiary, as HFS requires?</li>"
                "<li>Does it list each funeral good and service and its price?</li>"
                "<li>Which part of the price is for the burial space, which HFS "
                "does not cap, and which part is for the funeral itself?</li>"
                "<li>In which month will the money be paid, and does the "
                "Medicaid application ask for coverage of months before that?</li>"
                "<li>What cap applies this year to a contract funded with cash, "
                "and what conditions apply to one funded by assigning a life "
                "insurance policy? Ask the caseworker at the local DHS Family "
                "Community Resource Center.</li>"
                "</ul>",
                "<p>Money given away rather than spent on something the rules "
                "exempt is treated differently; <a href=\"/guides/illinois-medicaid-look-back-period/\">"
                "the Illinois Medicaid look-back period</a> explains how.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p><a href=\"/guides/illinois-medicaid-long-term-care/\">How "
                "Illinois Medicaid pays for long-term care</a> sets out the "
                "application itself. If you are still weighing what kind of care "
                "your parent needs, the <a href=\"/\">free six-question "
                "assessment</a> on this site asks for no name, no email and no "
                "phone number to see your results.</p>",
            ]),
        ],
    },
    {
        "slug": "senior-living-no-family-nearby-illinois",
        "bridge": ("Deciding who will speak for you is a separate question from "
                   "deciding what kind of care and help you need now, and the "
                   "second one is worth settling before you compare places."),
        "reviewed": "2026-12-12",
        "title": "Planning a Move to Senior Living With No Family Nearby: Who Decides and Signs in Illinois",
        "h1": "Planning a move to senior living with no family nearby: who decides and signs in Illinois",
        "desc": ("For an older adult in Illinois with no spouse or children "
                 "close by: who makes health care decisions if you cannot, why a "
                 "close friend comes after family in the state&rsquo;s order, how "
                 "a power of attorney lets you choose, and what to settle before "
                 "you tour."),
        "intent": "no family senior living who signs power of attorney close friend solo ager Illinois",
        "answer": ("If you cannot make health care decisions and have no advance "
                   "directive, Illinois law lets a health care surrogate be "
                   "chosen, in an order of priority that starts with a guardian "
                   "and family members and reaches a close friend only after "
                   "them. A health care power of attorney lets you choose the "
                   "person yourself while you can, and the Illinois Department of "
                   "Public Health says the agent cannot be your health care "
                   "provider. Guardianship goes through a court, and the State "
                   "Guardian serves only when no other person is suitable and "
                   "willing. Settling these papers first lets you compare and tour "
                   "communities on your own terms."),
        "sources": srcs("idph_adv_directives", "gac_faq", "gac_fact_sheet",
                        "idoa_ombudsman"),
        "body": [
            ("Who decides if you cannot, when no one has been named", [
                "<p>The Illinois Department of Public Health explains what happens "
                "when a person cannot make health care decisions and has no "
                "advance directive: &ldquo;If you cannot make health care decisions "
                "for yourself, a health care &ldquo;surrogate&rdquo; may be chosen "
                "for you.&rdquo; It adds that &ldquo;two doctors must certify that "
                "you cannot make health care decisions for yourself before a health "
                "care surrogate can be appointed.&rdquo;</p>",
                "<p>The surrogate comes from a fixed list. In the Department&rsquo;s "
                "words, a surrogate &ldquo;can be one of the following persons (in "
                "order of priority): guardian of the person, spouse, any adult "
                "child(ren), either parent, any adult brother or sister, any adult "
                "grandchild(ren), a close friend, or guardian of the estate.&rdquo; "
                "If you have no guardian of the person, spouse, adult children, "
                "living parent, brothers, sisters or adult grandchildren, a close "
                "friend is on that list, but only after every person ahead of "
                "them on it.</p>",
                "<p>A surrogate&rsquo;s authority has limits. The same page says a "
                "surrogate &ldquo;cannot tell your health care professional to "
                "withdraw or withhold life-sustaining treatment unless you have a "
                "&ldquo;qualifying condition&rdquo;&rdquo;, and that there are "
                "limits for certain mental health treatments. Its advice is "
                "plain: &ldquo;To avoid the decision-making limitations of a health "
                "care surrogate, you may want to consider having one or more "
                "advance directives.&rdquo;</p>",
            ]),
            ("Choosing the person yourself: a health care power of attorney", [
                "<p>The Department describes the health care power of attorney as "
                "the document that &ldquo;lets you choose someone to make health "
                "care decisions for you in the future, if you are no longer able to "
                "make these decisions for yourself.&rdquo; It also says: &ldquo;So "
                "long as you are able to make these decisions, you will have the "
                "power to do so.&rdquo;</p>",
                "<p>Points from the same page that matter when you have no family "
                "to fall back on:</p>",
                "<ul>"
                "<li>&ldquo;The agent you choose cannot be your health care "
                "professional or other health care provider.&rdquo;</li>"
                "<li>&ldquo;You should have someone who is not your agent witness "
                "your signing of the power of attorney.&rdquo;</li>"
                "<li>&ldquo;You can name a backup agent to act if the first one "
                "cannot or will not take action.&rdquo;</li>"
                "<li>&ldquo;You may use a standard health care power of attorney "
                "form or write your own.&rdquo;</li>"
                "</ul>",
                "<p>If the person you choose lives far away, the Department "
                "notes: &ldquo;Illinois law also allows you or your agent to "
                "present an electronic copy of an executed health care power of "
                "attorney if the original document is not available.&rdquo;</p>",
                "<p>The Department also suggests giving copies to your health care "
                "professionals and to the people you have appointed. "
                "<a href=\"/guides/illinois-advance-directive-power-of-attorney/\">"
                "Illinois advance directives and the power of attorney for health "
                "care</a> walks through the forms, and "
                "<a href=\"/guides/illinois-power-of-attorney-for-property/\">the "
                "Illinois power of attorney for property</a> covers money and "
                "bills.</p>",
            ]),
            ("Why guardianship is the last step, not the plan", [
                "<p>The Illinois Guardianship and Advocacy Commission says "
                "&ldquo;Guardianship always means the involvement of a court, with "
                "the likelihood of a public examination of one's private "
                "affairs.&rdquo; Its fact sheet for the Office of State Guardian "
                "says &ldquo;Guardianship should be considered a last resort&rdquo; "
                "and that &ldquo;By law, the Office of State Guardian serves as "
                "guardian only when no other person is suitable and willing to "
                "serve.&rdquo; The same fact sheet says: &ldquo;In addition to "
                "serving as guardian, the State Guardian offers guidance and advice "
                "to persons requesting such assistance.&rdquo; It gives its intake "
                "line as &ldquo;1-866-274-8023 (If outside the State of Illinois "
                "please dial 1-708-338-7500)&rdquo;.</p>",
                "<p>If a court ever has to appoint a guardian, a relative is not "
                "the only possibility. The fact sheet says &ldquo;Public and "
                "private not-for profit agencies also are eligible and encouraged "
                "to participate in the guardianship role&rdquo;, though &ldquo;Only "
                "agencies providing residential services to disabled persons "
                "residing in their facilities cannot serve as guardians.&rdquo; It "
                "adds that &ldquo;the disabled person may express a preference as "
                "to his guardian&rdquo; and that the judge &ldquo;will give "
                "consideration to the disabled person&rdquo;, but also that "
                "&ldquo;the Judge appoints whomever will make the best guardian "
                "and act in the best interest of the disabled person&rdquo;.</p>",
                "<p>The Commission lists ways that &ldquo;may avoid the need for "
                "guardianship&rdquo;, among them &ldquo;representative or "
                "protective payee ships, financial counseling and bill paying "
                "assistance programs, living trusts, homemaker and other in-home "
                "support programs, and other advocacy services&rdquo;. It also "
                "says a power of attorney&rsquo;s &ldquo;execution of the form "
                "requires no court involvement, and forms are readily "
                "available.&rdquo; "
                "<a href=\"/guides/illinois-parent-refuses-to-move-guardianship/\">"
                "When a parent refuses to move</a> explains how guardianship "
                "works if it ever comes to that.</p>",
            ]),
            ("When you move in: who signs, and who speaks up for you", [
                "<p>Before you sign anything, ask each community whom it needs as "
                "an emergency contact, whether anyone else must sign the contract "
                "with you, and what that person would be agreeing to. <a href=\"/guides/illinois-nursing-home-responsible-party/\">"
                "Signing as a nursing home&rsquo;s responsible party</a> explains "
                "what that signature can mean in a nursing home.</p>",
                "<p>Once you live in a long-term care setting, the Illinois "
                "Long-Term Care Ombudsman Program is on your side. The Illinois "
                "Department on Aging says ombudsmen &ldquo;make every reasonable "
                "effort to assist, empower, represent and intervene on behalf of "
                "the resident&rdquo; and that &ldquo;Ombudsman work is directed by "
                "the resident.&rdquo;</p>",
                "<p>You do not have to wait until you move in. Under the heading "
                "&ldquo;The Services Provided are Free of Charge&rdquo;, the "
                "Department lists, among others, a &ldquo;prospective "
                "resident&rdquo; of a long-term care facility and "
                "&ldquo;Individuals and families who are considering long-term "
                "care facility placement as a long-term care option&rdquo;.</p>",
            ]),
            ("Before you tour on your own", [
                "<ul>"
                "<li>Settle who your health care agent and backup agent are, and "
                "give them and your doctor copies.</li>"
                "<li>Decide who will handle money and bills if you cannot, and put "
                "it in a power of attorney for property.</li>"
                "<li>Ask each community whom it needs as an emergency contact, and "
                "whether anyone else must sign the contract.</li>"
                "<li>Take a written list of questions; "
                "<a href=\"/guides/assisted-living-quote-checklist-illinois/\">the "
                "assisted living quote checklist</a> sets out what to ask about "
                "the price.</li>"
                "</ul>",
                "<p>For the state offices that help older adults, see "
                "<a href=\"/guides/illinois-who-to-call/\">who to call in "
                "Illinois</a>. If you are not sure which level of care fits you, "
                "the <a href=\"/\">free six-question assessment</a> on this site "
                "asks for no name, no email and no phone number to see your "
                "results.</p>",
            ]),
        ],
    },
    {
        "slug": "talk-to-parent-about-assisted-living-illinois",
        "bridge": ("How to raise the subject is a different question from what "
                   "kind of help your parent actually needs, and it is easier to "
                   "talk about the second once you have a rough answer to it."),
        "reviewed": "2026-12-13",
        "title": "How to Talk to a Parent About Assisted Living in Illinois",
        "h1": "How to talk to your parent about assisted living: first steps Illinois already offers",
        "desc": ("Raising assisted living with a parent in Illinois: start with "
                 "what they want, let the free Senior HelpLine or the yearly "
                 "Medicare Wellness visit open the subject, try help at home or "
                 "adult day first, and make the first visit a meal, not a "
                 "decision."),
        "intent": "how to talk to parent about assisted living convince mom move senior living conversation Illinois",
        "answer": ("Start with what your parent wants their days to look like, "
                   "not with a place. Let someone outside the family look at the "
                   "needs: the Illinois Department on Aging&rsquo;s Senior HelpLine, "
                   "1-800-252-8966, says it can &ldquo;evaluate your needs and answer "
                   "your questions&rdquo;, and Medicare&rsquo;s yearly "
                   "&ldquo;Wellness&rdquo; visit is described by Medicare.gov as "
                   "&ldquo;a conversation-based visit&rdquo;. If your parent wants to "
                   "stay at home, help at home or adult day service may be the "
                   "first step. When you do look at communities, check the licence "
                   "together and make the first visit about a meal or an activity, "
                   "with nothing to decide that day."),
        "sources": srcs("idoa_helpline", "idoa_ccp", "medicare_awv",
                        "idoa_caregiver", "idph_al_div"),
        "body": [
            ("Start with what your parent wants, not with a place", [
                "<p>Most of what makes this conversation hard is that it can sound "
                "like a verdict on your parent. It goes better as a question about "
                "the life they want: where they want to spend their days, what has "
                "become tiring or worrying, and what they would miss. Ask, listen, "
                "and write down their own words. Those answers are what any later "
                "choice, at home or elsewhere, has to serve.</p>",
                "<p>Say what you have noticed plainly and without a list of "
                "failures, and say why it matters to you. If you saw changes during "
                "a visit, the guide to <a href=\"/guides/noticed-changes-in-parent-holiday-visit/\">"
                "noticing changes in a parent over the holidays</a> covers what to "
                "write down first. If brothers and sisters need to agree before "
                "anyone talks to your parent, see <a href=\"/guides/family-meeting-parent-care-siblings-illinois/\">"
                "holding a family meeting about a parent&rsquo;s care</a>.</p>",
            ]),
            ("Let someone outside the family look at the needs", [
                "<p>A parent who will not hear it from a son or daughter may hear "
                "it from someone neutral. The Illinois Department on Aging runs a "
                "Senior HelpLine at 1-800-252-8966. Its page says: &ldquo;We can "
                "help you locate services in your community, evaluate your needs "
                "and answer your questions, connect you with local care "
                "coordination services, and provide helpful information, "
                "assistance, and literature.&rdquo; It gives its hours as "
                "&ldquo;Monday through Friday, from 8:30 a.m. to 5:00 p.m.&rdquo;, "
                "and says the HelpLine links &ldquo;individuals aged 60 and older "
                "and their caregivers to local resources and support services in "
                "their communities.&rdquo; Your parent can make the call, or you "
                "can make it together.</p>",
                "<p>The local care coordination services it mentions belong to the "
                "Department&rsquo;s Community Care Program. In the Department&rsquo;s "
                "words, its services &ldquo;are coordinated on a community level by "
                "local organizations called Care Coordination Units (CCUs) that are "
                "part of our Aging Network.&rdquo; The programme&rsquo;s page lists "
                "who qualifies: people &ldquo;60 years old or older&rdquo; who are "
                "U.S. citizens or eligible non-citizens, &ldquo;Residents of "
                "Illinois&rdquo;, with &ldquo;non-exempt assets of $17,500 or "
                "less&rdquo; (it adds: &ldquo;Your home, car, or personal "
                "furnishings are classified as exempt assets.&rdquo;), with "
                "&ldquo;an assessed need for long-term care (to be at risk for "
                "nursing facility placement as measured by the Determination of "
                "Need (DON) assessment)&rdquo;, and who &ldquo;Apply for and, if "
                "eligible, enroll in Medicaid&rdquo;. The page does not say whether a "
                "Care Coordination Unit will assess a parent who does not meet these "
                "requirements. For any parent aged 60 or older, the Senior HelpLine "
                "page says: &ldquo;Professional staff briefly assess needs, send "
                "literature, and write referrals&rdquo;.</p>",
                "<p>Before you call, the HelpLine page says &ldquo;It is helpful to "
                "have&rdquo; your parent&rsquo;s name, age and address, the services "
                "they already receive and a daytime telephone number. For people who "
                "are deaf or have speech impairments it says to &ldquo;dial 711 "
                "(Illinois Relay)&rdquo;. If you live in another state, the "
                "Department&rsquo;s caregiver page answers that case: &ldquo;Contact a "
                "Caregiver Resource Center located near your relative's home and "
                "inquire about services.&rdquo;</p>",
            ]),
            ("The doctor&rsquo;s visit as a natural opening", [
                "<p>If your parent has had Medicare Part B for more than 12 months, "
                "the yearly &ldquo;Wellness&rdquo; visit is a calmer setting for the "
                "subject than the kitchen table. Medicare.gov says the first one "
                "&ldquo;can&rsquo;t take place within 12 months of your Part B "
                "enrollment&rdquo; or of the &ldquo;Welcome to Medicare&rdquo; "
                "preventive visit, and that it is covered once every 12 months. That "
                "page describes Part B; a parent in a Medicare Advantage plan should "
                "ask the plan. Medicare.gov calls the visit &ldquo;a "
                "conversation-based visit&rdquo; and says &ldquo;It isn&rsquo;t a "
                "routine physical exam.&rdquo; During the visit the provider will "
                "&ldquo;Perform a cognitive assessment to look for signs of "
                "dementia, including Alzheimer&rsquo;s disease&rdquo; and will "
                "&ldquo;Offer to talk with you about creating advance "
                "directives.&rdquo; If the provider thinks there may be cognitive "
                "impairment, &ldquo;Medicare covers a separate visit to do a more "
                "thorough review of your cognitive function and check for conditions "
                "like dementia, depression, anxiety, or delirium.&rdquo; Under Part B "
                "your parent pays nothing for the Wellness visit itself if the "
                "provider accepts assignment. Medicare.gov says coinsurance may be "
                "due, and &ldquo;the Part B deductible may apply if your provider "
                "performs additional tests or services during the same visit that "
                "Medicare doesn't cover under this preventive benefit.&rdquo; It "
                "adds: &ldquo;If Medicare doesn't cover the additional tests or "
                "services (like a routine physical exam), you may have to pay the "
                "full amount.&rdquo;</p>",
                "<p>Medicare.gov also says: &ldquo;If you have specific concerns "
                "about your health, you should schedule a separate appointment to "
                "discuss those, so your &ldquo;Wellness&rdquo; visit stays focused on "
                "prevention.&rdquo; If what worries you is a specific change, ask "
                "your parent whether you may come along to that separate "
                "appointment.</p>",
            ]),
            ("If your parent wants to stay at home, start there", [
                "<p>Many parents hear &ldquo;assisted living&rdquo; as the only "
                "option on the table. It is not, and saying so can lower the "
                "temperature. For a parent who meets the eligibility rules above, the "
                "Community Care Program&rsquo;s services &ldquo;include comprehensive care coordination, adult day "
                "services, in-home services, emergency home response services, and "
                "automated medication dispenser service.&rdquo; The Department&rsquo;s "
                "page does not say what these services cost for someone who does not "
                "qualify.</p>",
                "<p>Adult day service can be a first step out of the house. The "
                "Department describes the programme&rsquo;s adult day service as &ldquo;designed especially for older "
                "adults who want to remain in the community but who cannot be home "
                "alone during the day due to a physical, social, and/or mental "
                "impairment&rdquo;, and says &ldquo;Nutritious lunches and snacks are "
                "served&rdquo;. For the family member doing the caring, the "
                "Department&rsquo;s caregiver page answers the question of help "
                "during evenings or weekends with: &ldquo;Inquire at your local "
                "Caregiver Resource Center about respite care.&rdquo;</p>",
                "<p>If help at home is tried and is not enough, that experience "
                "becomes part of the next conversation, and it is your "
                "parent&rsquo;s experience, not your opinion. The guide to <a "
                "href=\"/guides/home-care-or-assisted-living-illinois/\">home care "
                "or assisted living in Illinois</a> compares the two.</p>",
            ]),
            ("When you look at communities: a visit, not a decision", [
                "<p>Check together that a community is licensed. The Illinois "
                "Department of Public Health says its Division of Assisted Living "
                "&ldquo;is responsible for all state licensure and survey processes "
                "for Assisted Living and Shared Housing establishments.&rdquo; The "
                "guide to <a href=\"/guides/licensed-assisted-living-evanston-idph-list/\">"
                "licensed assisted living near Evanston</a> shows how to read the "
                "state&rsquo;s list.</p>",
                "<p>Make the first visit about something your parent would enjoy, "
                "such as a meal or an activity, and agree beforehand that nobody "
                "decides anything that day. Let your parent ask the questions that "
                "matter to them; the <a href=\"/guides/assisted-living-quote-checklist-illinois/\">"
                "checklist for an assisted living quote</a> covers the costs to ask "
                "about. If your parent says no to every step, the guide to <a "
                "href=\"/guides/illinois-parent-refuses-to-move-guardianship/\">a "
                "parent who refuses to move</a> explains what Illinois says to try "
                "first. If you are not sure which level of care fits, the <a "
                "href=\"/\">free six-question assessment</a> on this site asks for no "
                "name, no email and no phone number to see your results.</p>",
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
<meta name="twitter:card" content="summary_large_image" />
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
      <a class="nav__cta" href="/#assessment"><span class="nav__cta-long">Start assessment</span><span class="nav__cta-short">Start</span></a>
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

<main class="band">
  <div class="wrap {wrapcls}">
"""

FOOT = """  </div>
</main>

<footer class="foot">
  <div class="wrap">
    <p class="foot__name">Evanston Senior Care Guide</p>
    <p>Independently developed by an employee of Westminster Place. This is not
      an official Westminster Place website. I receive no referral fees from
      Westminster Place. If you ask to be contacted about a tour, your details
      are passed to Westminster Place because that is what you asked for;
      nothing is passed on unless you tick that permission box.</p>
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
            '  "about": { "@type": "Thing", "name": "Senior care in Evanston, Illinois" }\n'
            '}\n</script>') % (
        js(g["title"]), js(strip_tags(g["desc"])), js(canon), reviewed_iso(g))


def js(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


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
    "illinois-medicaid-look-back-period",
    "va-aid-and-attendance-benefit",
    "va-veteran-directed-care-program",
    "va-nursing-home-and-respite-care",
    "illinois-medicare-savings-program",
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


def related(g):
    others = [x for x in GUIDES if x["slug"] != g["slug"]][:3]
    items = "".join(
        '<li><a href="/guides/%s/">%s</a></li>' % (o["slug"], o["h1"].replace("&mdash;", "—"))
        for o in others)
    return ('<section class="res__block">\n'
            '<h2 class="res__h">Related guides</h2>\n'
            '<ul class="res__list">%s</ul>\n%s</section>' % (items, pay_nav_line(g)))


def sources_block(g):
    items = "".join(
        '<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (url, name)
        for name, url in g["sources"])
    return ('<section class="res__block">\n'
            '<h2 class="res__h">Sources</h2>\n'
            '<ul class="res__list">%s</ul>\n'
            '<p class="visit__fine">Every figure on this page was read from the '
            'source listed above on %s. Figures change; the review date tells you '
            'how fresh this page is.</p>\n</section>' % (items, reviewed_human(g)))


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
            '<p class="bridge__go"><a href="/#assessment">Try the free '
            'six-question assessment</a> &mdash; about two minutes, no name, '
            'no email and no phone number, and your answers never leave your '
            'device. It is educational guidance, not a diagnosis.</p>\n'
            '</aside>' % text)


def build_guide(g):
    canon = "%s/guides/%s/" % (SITE, g["slug"])
    parts = [HEAD.format(title=g["title"], desc=strip_tags(g["desc"]),
                         canon=canon, site=SITE, jsonld=article_jsonld(g, canon),
                         wrapcls="narrow")]
    parts.append('<p class="eyebrow"><a href="/guides/">Care Guides</a></p>\n')
    parts.append('<h1 class="h2">%s</h1>\n' % g["h1"])
    parts.append('<div class="res__why">\n<p class="res__why-label">Short answer</p>\n'
                 '<p>%s</p>\n</div>\n' % g["answer"])
    lead = DIAGRAMS.get((g["slug"], None))
    if lead:
        parts.append(lead + "\n")
    for i, (heading, paras) in enumerate(g["body"]):
        dia = DIAGRAMS.get((g["slug"], strip_tags(heading)))
        body = "\n".join(paras) + (("\n" + dia) if dia else "")
        parts.append('<section class="res__block">\n<h2 class="res__h">%s</h2>\n%s\n</section>\n'
                     % (heading, body))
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
    "assisted-living-cost-illinois": (
        "Costs",
        "What assisted living actually costs in Illinois",
        "The statewide median, what it does and does not include, and the "
        "four charges that appear after you move in."),
    "does-medicare-pay-for-senior-care": (
        "Medicare",
        "Does Medicare pay for assisted living or nursing home care?",
        "What Medicare covers, what it never covers, and the one reason "
        "families are most often given wrongly when coverage ends."),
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
    "illinois-medicare-savings-program": (
        "Paying with Medicaid",
        "Can Illinois help pay my parent's Medicare premium?",
        "QMB, SLMB and QI are three Medicaid-run tiers that pay part or "
        "all of a Medicare premium — what each covers, the state's dated "
        "2026 limits, and the older figures this guide would not use."),
    "illinois-advance-directive-power-of-attorney": (
        "Legal and planning",
        "Does my parent need a power of attorney for health care?",
        "Illinois does not require one, but without it the state still "
        "names a decision-maker in a fixed order you do not get to "
        "choose — what each of Illinois's four advance directives does."),
    "illinois-benefit-access-program": (
        "Costs",
        "Free transit and a cheaper license plate for seniors",
        "A state programme gives income-eligible seniors free public "
        "transit rides and a discounted vehicle registration — the "
        "income limits and how to apply, read off the Department on "
        "Aging's own page."),
    "illinois-home-delivered-meals": (
        "Staying at home",
        "Can my parent get home-delivered meals in Illinois?",
        "A state-funded nutrition programme delivers meals to older "
        "adults who cannot easily cook or shop for themselves — what "
        "it covers, and who to call."),
    "illinois-elder-abuse-reporting": (
        "Staying at home",
        "What to do about suspected elder abuse at home",
        "A statewide Adult Protective Services hotline covers abuse, "
        "neglect, exploitation and self-neglect of an older adult living "
        "at home — a different line from the one for a care facility."),
    "illinois-nursing-home-resident-rights": (
        "Checking a community",
        "What rights does your parent have in a care facility?",
        "The Illinois Department on Aging's own brochure, read in full: "
        "money, privacy, discharge and grievance rights a facility "
        "cannot override."),
    "va-nursing-home-and-respite-care": (
        "Veterans' benefits",
        "Can the VA provide nursing home care, or give a caregiver a break?",
        "A VA-run nursing home, a respite stay, and other care VA provides "
        "or pays for directly, not a pension cheque — and the one "
        "thing, in VA.gov's own words, it will not cover."),
    "medicare-home-health-care": (
        "Medicare",
        "Does Medicare pay for a home health aide or nurse at home?",
        "Medicare pays $0 for a covered home health visit — but only "
        "while a doctor-ordered skilled need and homebound status both "
        "hold, and a home health aide alone is never covered."),
    "va-caregiver-support-program": (
        "Veterans' benefits",
        "Can a family caregiver get paid by the VA?",
        "A VA programme pays a monthly stipend to a qualifying family "
        "caregiver, in VA.gov's own words — who the veteran and the "
        "caregiver each have to be, and the wider programme for "
        "everyone else."),
    "illinois-pace-program": (
        "Staying at home",
        "Is PACE available for a parent in Evanston?",
        "A joint Medicare and Medicaid programme pays for full medical and "
        "personal care so an older adult can avoid a nursing home — but "
        "Illinois runs it in only five regions, and this guide checked "
        "whether Evanston is one of them."),
    "illinois-home-caregiver-background-check": (
        "Staying at home",
        "Is it safe to hire a caregiver directly in Illinois?",
        "An agency runs the background check for you. Hiring directly, "
        "the state says the check is yours to make — and names the free "
        "registry that does it."),
    "illinois-money-management-program": (
        "Legal and planning",
        "Who can help my parent pay bills in Illinois?",
        "A state-run volunteer can budget, pay bills and even act as "
        "Social Security representative payee — but only through two "
        "eligibility paths, and only where a Program Site actually "
        "reaches."),
    "illinois-home-care-ombudsman-program": (
        "Staying at home",
        "What to do when in-home care isn't working in Illinois",
        "A free, confidential advocate for a denial letter, an "
        "unresponsive care coordinator or a grievance — for home care "
        "arranged through a Medicaid managed care plan or waiver."),
    "medicare-extra-help-prescription-drug-costs": (
        "Medicare",
        "Does your parent qualify for Extra Help with drug costs?",
        "A Medicare program that can bring a Part D premium and "
        "deductible to $0 and cap copays at a few dollars — who "
        "qualifies automatically, the 2026 limits, and how to apply."),
    "va-home-based-primary-care-and-aide": (
        "Veterans' benefits",
        "Can the VA send a doctor or an aide to your veteran's house?",
        "Two separate VA home programmes, in VA.gov's own words — a "
        "medical team, and a trained aide — and how each differs from "
        "Veteran Directed Care and the caregiver stipend."),
    "illinois-nursing-home-preadmission-screening": (
        "Paying with Medicaid",
        "Does my parent need to be screened before a nursing home?",
        "Illinois law requires a screening before anyone is admitted to a "
        "nursing facility, regardless of how they are paying — what it "
        "checks, who performs it, and what happens if it is skipped."),
    "illinois-fide-snp-explained": (
        "Paying with Medicaid",
        "What replaced MMAI for dual-eligible seniors in Illinois",
        "Illinois ended MMAI on 31 December 2025 for a FIDE SNP plan — what "
        "moved automatically, who has to choose, and who cannot enrol in "
        "one at all."),
    "medicare-durable-medical-equipment-coverage": (
        "Medicare",
        "Does Medicare pay for a wheelchair or hospital bed?",
        "Part B covers durable medical equipment for home use, in "
        "Medicare.gov's own words — but only from an enrolled supplier, "
        "and a power wheelchair carries an extra step most families never "
        "hear about until the claim is denied."),
    "illinois-medicaid-look-back-period": (
        "Paying with Medicaid",
        "Will giving money away affect Medicaid eligibility?",
        "Illinois reviews the five years before a long-term-care application "
        "for gifts and underpriced transfers — what triggers a penalty, what "
        "does not, and when it actually starts, read off HFS's own brochure."),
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
    "medicare-fast-appeal-hospital-rehab-discharge": (
        "Medicare",
        "Discharged too soon? How a Medicare fast appeal works",
        "The two notices, the deadlines and who pays while you wait when a "
        "hospital or rehab stay is ending, read off Medicare.gov."),
    "illinois-medicaid-pending-nursing-home": (
        "Paying with Medicaid",
        "Medicaid pending in an Illinois nursing home?",
        "How long the state has to decide, what Provisional Eligibility is, "
        "and what your parent may owe while you wait, read off HFS and the "
        "Auditor General."),
    "illinois-parent-refuses-to-move-guardianship": (
        "Legal and planning",
        "Parent refuses to move? Illinois options and guardianship",
        "Illinois presumes an adult decides where they live. What the state "
        "says to try first, when guardianship applies and how the court "
        "process works, read off the Guardianship and Advocacy Commission."),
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
    "illinois-nursing-home-bed-hold-hospitalization": (
        "Checking a community",
        "Will a nursing home hold my parent's bed during a hospital stay?",
        "The federal written-notice rule, who pays, and the readmission "
        "right, read off CMS's surveyor guidance and an Illinois HFS "
        "notice."),
    "parent-keeps-falling-at-home-illinois": (
        "Staying at home",
        "My parent keeps falling at home: what now?",
        "What Medicare pays for after a fall, the 3-day hospital rule for "
        "rehab, a falls review at the Wellness visit, and Illinois help."),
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
    "illinois-hire-family-member-caregiver": (
        "Staying at home",
        "Can a family member get paid to give care in Illinois?",
        "How the Community Care Program lets an in-home service provider hire "
        "a relative, including a spouse, as a paid Home Care Aide."),
    "assisted-living-money-runs-out-illinois": (
        "Costs",
        "What happens when the money for assisted living runs out?",
        "Medicare will not pay; Illinois' Supportive Living Program, nursing "
        "home Medicaid, the 30-day notice rule and what to ask before signing."),
    "incontinence-supplies-medicare-medicaid-illinois": (
        "Medicare",
        "Does Medicare or Medicaid pay for incontinence supplies?",
        "Original Medicare does not; what Part B covers, what Illinois Medicaid "
        "pays for, Medicare Advantage extras and the federal tax rule."),
    "selling-parents-house-illinois-medicaid": (
        "Paying with Medicaid",
        "Should we sell our parent's house to pay for care in Illinois?",
        "How Illinois HFS treats the home while lived in, while listed for "
        "sale, and after it actually sells, read off the state's own "
        "resource and long-term-care eligibility rules."),
    "call-medicare-for-parent-authorization": (
        "Medicare",
        "Can I call Medicare for my parent?",
        "1-800-MEDICARE needs your parent's verbal permission or the CMS-10106 "
        "form; online, you can call straight away."),
    "parent-living-alone-lonely-illinois": (
        "Staying at home",
        "My parent lives alone and is lonely: what help is there?",
        "The Senior HelpLine, Illinois Care Connections devices for isolated "
        "adults 60+, group meals, and the Medicare depression screening."),
    "parent-losing-sight-medicare-va-illinois": (
        "Medicare",
        "Our parent is losing their sight: what does Medicare pay for?",
        "Eye exams and treatment Part B covers, glasses it does not, VA "
        "low-vision rehabilitation at Hines, and Illinois help for 55+."),
    "parent-hearing-loss-hearing-aids-illinois": (
        "Medicare",
        "Our parent is losing their hearing: who pays for hearing aids?",
        "Hearing tests Part B covers, hearing aids it does not, Illinois "
        "Medicaid and VA hearing aids, and Illinois's 30-business-day trial."),
    "parent-dental-dentures-medicare-medicaid-illinois": (
        "Medicare",
        "Does Medicare or Illinois Medicaid pay for dental care and dentures?",
        "What Original Medicare covers (very little), Illinois Medicaid's adult "
        "dental services, dentures included, and VA dental classes."),
    "home-modifications-stair-lift-ramp-illinois": (
        "Staying at home",
        "Who pays for a stair lift, grab bars or a ramp?",
        "Medicare's own rules say no to grab bars and stair lifts. What a Medicare Advantage "
        "plan may cover, what the VA's HISA grant pays, and where to ask in "
        "Illinois."),
    "licensed-assisted-living-evanston-idph-list": (
        "Checking a community",
        "Which assisted living is licensed in Evanston?",
        "The four establishments IDPH's licensing lookup lists in Evanston, "
        "alphabetical, with the same official facts for each."),
    "elderly-parent-scammed-illinois": (
        "Staying at home",
        "Our parent keeps getting scammed: what do we do?",
        "Where Illinois says to report a scam by a stranger, Medicare fraud and "
        "money taken by someone your parent knows."),
    "does-medicare-pay-for-palliative-care": (
        "Medicare",
        "Does Medicare pay for palliative care?",
        "Palliative care is paid through ordinary Part A and B billing, not a "
        "separate benefit. How it differs from hospice, and what the VA offers."),
    "illinois-who-to-call": (
        "Getting oriented",
        "Who to call in Illinois when an older parent needs help",
        "The statewide lines: the Senior HelpLine, abuse reporting, care "
        "facility complaints, help at home and caregiver centres."),
    "illinois-medicaid-redetermination-renewal": (
        "Paying with Medicaid",
        "How to renew Illinois Medicaid for long-term care",
        "The annual redetermination: the two forms HFS sends, what happens "
        "if one is missed, and how a family member can be set up to handle "
        "it."),
    "family-meeting-parent-care-siblings-illinois": (
        "Getting oriented",
        "Brothers and sisters disagree about a parent's care",
        "How to hold the family meeting: what to settle, the Illinois papers "
        "that decide who can sign, and help for a sibling in another state."),
    "parent-limited-english-interpreter-illinois": (
        "Checking a community",
        "When a parent speaks little English",
        "What Illinois asks of health facilities, Medicare's free interpreter "
        "line, nursing home rights in your parent's language, and what to ask "
        "an assisted living community."),
    "illinois-medicaid-prepaid-funeral": (
        "Paying with Medicaid",
        "Prepaying a parent's funeral before Illinois Medicaid",
        "How HFS counts a prepaid funeral or burial contract, the burial "
        "space, life insurance assigned to a funeral home, and why the month "
        "you buy it matters."),
    "senior-living-no-family-nearby-illinois": (
        "Legal and planning",
        "Planning a move with no family nearby",
        "Who decides if you cannot, where a close friend stands in Illinois, "
        "choosing your own agent, and what to settle before you tour."),
    "talk-to-parent-about-assisted-living-illinois": (
        "Getting oriented",
        "Talking to a parent about assisted living",
        "Start with what your parent wants, let the Senior HelpLine or the "
        "Wellness visit open the subject, try help at home first, and make the "
        "first visit a meal."),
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
            + '<p class="visit__fine">Last reviewed %s.</p>\n' % reviewed_human({"reviewed": newest_reviewed()})
            + FOOT.replace("</body>", '<script src="/guides.js"></script>\n</body>'))


def build_sitemap():
    """Generated from the GUIDES list — adding a guide updates the sitemap."""
    # lastmod is PER URL. Stamping every page with today's date because one
    # guide changed tells a crawler that six unchanged pages were rewritten -
    # untrue, and the fastest way to teach it to ignore the field entirely.
    # A guide's lastmod is its own review date.
    newest = newest_reviewed()
    urls = [(SITE + "/", "1.0", "monthly", newest),
            (SITE + "/guides/", "0.8", "monthly", newest)]
    urls += [(SITE + "/guides/%s/" % g["slug"], "0.7", "yearly", reviewed_iso(g))
             for g in GUIDES]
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
                 "guides.js", "index.html", "paying-nav.js"]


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
            shutil.copyfile(name, dest)
            copied.append(name)
    return copied


def main():
    check_categories()
    os.makedirs(OUT, exist_ok=True)
    for name in sync_assets():
        print("  synced to _dist: %s" % name)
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
    p = os.path.join(OUT, "index.html")
    io.open(p, "w", encoding="utf-8", newline="").write(build_index())
    print("  %-42s %6d bytes" % ("/guides/", os.path.getsize(p)))
    io.open("_dist/sitemap.xml", "w", encoding="utf-8", newline="").write(build_sitemap())
    io.open("sitemap.xml", "w", encoding="utf-8", newline="").write(build_sitemap())
    print("  sitemap.xml regenerated with %d URLs" % (len(GUIDES) + 3))


if __name__ == "__main__":
    main()
