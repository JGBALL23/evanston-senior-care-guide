#!/usr/bin/env python3
"""Writes /senior-living-evanston/index.html from data/evanston-communities.json.

The page has two states, set by "names_published" in the data file:
- not true: it names no community and gives, by kind of care, the public list,
  the count on it and this guide's own page;
- true: it also lists every place, one card per kind of care it offers.

What the list is, and what it is not:
- Alphabetical inside each kind, with the same fields and the same links for
  every place of a kind, each from the public record or the community's own
  site, with the day it was read.
- No ranking, no score of its own, no recommendation, no price.
- Every card links the community's own contact page. No card has a link that
  the other cards of its kind do not have. No tour link on the page.
- Nothing is counted here that the site does not count elsewhere.

Run from the repository root:  python3 tools/build_hub.py
Then python3 build-guides.py copies it to _dist (SHARED_ASSETS).
"""
import io
import re, json, os, sys

SITE = "https://evanstonseniorcareguide.com"
SLUG = "senior-living-evanston"
# 2 Jan 2027 (ESCG worker ACQ-2118): the number of towns the request for help covers, read from TOWNS in
# netlify/functions/help-answer.mjs, so that no page says a number of its own.
_HA = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "netlify", "functions", "help-answer.mjs"),
              encoding="utf-8").read()
TOWN_COUNT = len(re.findall(r'"([^"]+)"', re.search(r"export const TOWNS = \[(.*?)\];", _HA, re.S).group(1)))
TOWNS_MARK = "@@TOWN_COUNT@@"
OUT = os.path.join(SLUG, "index.html")
DATA = os.path.join("data", "evanston-communities.json")
RECORDS = os.path.join("data", "evanston-records.json")

TITLE = "Senior Living in Evanston, IL: Communities by Kind of Care"
DESC = ("The 16 senior communities with an Evanston address, by kind of care: "
        "assisted living, memory care, independent living, nursing homes and "
        "affordable senior apartments. Public records, no ranking, no sign-up.")

# kind key -> (anchor, heading, short label for the chips)
KINDS = [
    ("assisted", "assisted-living", "Assisted living", "Assisted living"),
    ("memory", "memory-care", "Memory care", "Memory care"),
    ("independent", "independent-living", "Independent living and 55+ apartments", "Independent living"),
    ("nursing", "nursing-homes", "Nursing homes and short-term rehab", "Nursing home or rehab"),
    ("affordable", "affordable-senior-apartments", "Affordable senior apartments", "Affordable apartments"),
]

# A deeper page for a kind is linked only when it exists in the build, so the
# page never points at a draft that has not been published.
DEEPER = {
    "assisted": [("assisted-living-evanston/index.html", "/assisted-living-evanston/",
                  "How to compare assisted living in Evanston: licenses, costs and tour questions")],
    "memory": [("memory-care-near-evanston/index.html", "/memory-care-near-evanston/",
                "Every memory care place near Evanston, with its starting price"),
               ("guides/memory-care-evanston/index.html", "/guides/memory-care-evanston/",
                "Memory care in Evanston: how to check, compare and pay")],
    "independent": [("guides/independent-living-evanston/index.html", "/guides/independent-living-evanston/",
                     "Independent living in Evanston: what it is and what to ask"),
                    ("guides/life-plan-communities-evanston/index.html", "/guides/life-plan-communities-evanston/",
                     "Life plan communities in Evanston: what each one says")],
    "nursing": [("guides/nursing-homes-evanston/index.html", "/guides/nursing-homes-evanston/",
                 "Nursing homes and short-term rehab in Evanston: what to check and what Medicare pays")],
    "affordable": [],
}
PRICES = ("guides/assisted-living-cost-evanston/index.html", "/guides/assisted-living-cost-evanston/",
          "What each Evanston community publishes about price")

NAV = """<nav class="nav" aria-label="Primary">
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
      <a href="/senior-living-evanston/" aria-current="page">Find a community</a>
      <a href="/#cost">Costs</a>
      <a href="/#paying-nav"><span class="nav__long">Paying for care</span><span class="nav__short">How to pay</span></a>
      <a href="/#tour">Tour questions</a>
      <a href="/guides/">Care Guides</a>
      <button class="nav__toggle" id="navToggle" type="button"
              aria-expanded="false" aria-controls="navMenu">
        <span class="nav__toggle-bars" aria-hidden="true"><span></span><span></span><span></span></span>
        Menu
      </button>
      <a class="nav__cta" href="/help/"><span class="nav__cta-long">Help me find a place</span><span class="nav__cta-short">Find a place</span></a>
    </div>
  </div>
  <div class="nav__menu" id="navMenu" hidden>
    <div class="wrap">
      <a href="/">Home</a>
      <a href="/senior-living-evanston/">Senior living in Evanston</a>
      <a href="/help/">Help finding a community</a>
      <a href="/#cost">Costs</a>
      <a href="/#paying-nav">Paying for care</a>
      <a href="/#tour">Tour questions</a>
      <a href="/#levels">Levels of living &amp; care</a>
      <a href="/guides/">Care Guides</a>
      <a href="/#assessment">Start assessment</a>
    </div>
  </div>
</nav>"""


BEDS = [("skilled", "skilled nursing"), ("intermediate", "intermediate care"), ("sheltered", "sheltered care")]


def beds(state):
    """The bed counts of a State long term care license, the zero ones left out."""
    return ", ".join("%d %s" % (state[k], label) for k, label in BEDS if state.get(k))


def facts(kind, c, read, rec):
    k = c["kinds"][kind]
    if kind == "assisted":
        r = rec[c["slug"]]
        last = next(v["ended"] for v in r["visits"] if "annual" in v["why"])
        out = ["License: %s, to %s" % (r["license"].lower(), r["to"]),
               "Units: %s" % k["units"].replace(" units", ""),
               "Alzheimer&rsquo;s Special Care Program: %s" % r["program"],
               "Last yearly inspection: %s" % last]
        if k.get("record_name"):
            out.append("On the record as %s" % k["record_name"])
        return out, "Illinois Department of Public Health lookup, read %s" % read["idph"]
    if kind == "memory":
        if k.get("record") == "long term care":
            what = "The State&rsquo;s long term care record, the nursing home&rsquo;s, lists an Alzheimer&rsquo;s Special Care Program here."
        else:
            what = "The State&rsquo;s assisted living record lists an Alzheimer&rsquo;s Special Care Program here: %s." % k["units"]
        return what, "Illinois Department of Public Health lookup, read %s" % read["idph"]
    if kind == "nursing":
        only = ", Medicare only" if k.get("medicare_only") else ""
        return (["Medicare&rsquo;s overall rating: %d of 5" % k["rating"],
                 "Certified beds: %d%s" % (k["beds"], only),
                 "State license: %s" % beds(k["state"])],
                "Medicare&rsquo;s data of %s; the State&rsquo;s lookup; both read %s" % (read["cms_data"], read["cms"]))
    if kind == "independent":
        return (k["fact"], "Its own site, read %s" % read["own_sites"])
    if kind == "affordable":
        src = "HUD&rsquo;s record" if k.get("source") == "hud" else "The Housing Authority of Cook County&rsquo;s page"
        line = "%s, read %s" % (src, read["hud"])
        # 29 Dec 2026 (ESCG worker ACQ-1978): a second source read on its own
        # day (the Housing Authority's page beside HUD's record).
        if k.get("also"):
            line += "; the Housing Authority of Cook County&rsquo;s page, read %s" % k["also"]["read"]
        return (k["fact"], line)
    raise SystemExit("unknown kind " + kind)


def card(kind, c, read, rec):
    """One place in one kind of care. The same lines and links for every place
    of the kind; "*" marks the places the disclosure at the top of the page is about."""
    fact, src = facts(kind, c, read, rec)
    if isinstance(fact, list):
        fact = "<br />\n          ".join(fact)
    out = ['      <li class="place" id="%s-%s">' % (kind, c["slug"]),
           '        <h3 class="place__name">%s%s</h3>' % (c["name"], "*" if c.get("employer") or c.get("employer_group") else ""),
           '        <p class="place__addr">%s, Evanston</p>' % c["address"],
           '        <p class="place__fact">%s</p>' % fact,
           '        <p class="place__src">%s.</p>' % src]
    if c.get("address_note") and kind == "nursing" and not c["kinds"].get("assisted"):
        out.append('        <p class="place__src">%s</p>' % c["address_note"])
    acts = []
    if kind == "assisted":
        acts.append('<a class="place__go" href="/%s/%s/">Its license, inspection dates and reports</a>' % (SLUG, c["slug"]))
    if kind == "nursing":
        acts.append('<a class="place__go" href="https://www.medicare.gov/care-compare/details/nursing-home/%s" target="_blank" rel="noopener">'
                    'Its record on Care Compare <span aria-hidden="true">&#8599;</span></a>' % c["kinds"]["nursing"]["ccn"])
    if c.get("contact"):
        acts.append('<a class="place__go" href="%s" target="_blank" rel="noopener" data-own-site>%s <span aria-hidden="true">&#8599;</span></a>'
                    % (c["contact"]["url"], c["contact"]["label"]))
    elif c.get("phone_record"):
        acts.append('<span class="place__tel">Telephone on HUD&rsquo;s record: %s</span>' % c["phone_record"])
    if acts:
        out.append('        <p class="place__acts">%s</p>' % "\n          ".join(acts))
    out.append('      </li>')
    return "\n".join(out)


# The short disclosure, word for word as on every other page of the site
# (build-guides.py, DISCLOSURE). It is said once on a page; the full one is
# on the methodology page.
SAID = "<strong>Disclosure:</strong> the author of this guide works at Westminster Place."
FULL = '<a href="/sourcing/#disclosure">Full disclosure</a>'
FOOT = """Evanston Senior Care Guide is an independent educational resource
      and currently receives no referral fees or commissions."""

# ---- The unnamed state. While data["names_published"] is not true the page
# names no community. For each kind of care it gives the public list, the
# count on that list, and this guide's own Evanston page. The named state
# keeps the same introductions and links and adds the cards.
TITLE_HELD = "Senior Living in Evanston, IL: Where to Look, by Kind of Care"
DESC_HELD = ("Assisted living, memory care, independent living and nursing homes in "
             "Evanston, IL: where the public lists are, what to check and what to ask. No sign-up.")
HELD_KINDS = ("assisted", "memory", "independent", "nursing")
HELD_N = {"assisted": "on the State&rsquo;s list", "memory": "state-listed programs",
          "nursing": "on Medicare&rsquo;s list"}
INTRO_HELD = {
    "assisted": ("Illinois licenses assisted living. The State&rsquo;s list shows %(n)d licensed establishments with an "
                 "Evanston address (read %(idph)s). Look each one up there before a visit: the record shows its license and its status."),
    "memory": ("On the State&rsquo;s assisted living record, memory care shows as an Alzheimer&rsquo;s Special Care Program. "
               "The record lists one at %(n_al)d Evanston establishments (read %(idph)s). The State&rsquo;s long term care records "
               "list a program at %(n_ltc)d Evanston nursing home. A nursing home can also have a dementia "
               "unit: ask each place which license its memory care is under."),
    "independent": ("Housing with services, not care. It has no state care license that this guide could find, so there is no "
                    "public list to check. What a community says about itself, and what its contract says, is what there is."),
    "nursing": ("Medicare&rsquo;s list shows %(n)d nursing homes with an Evanston address (read %(cms)s). Each has Medicare&rsquo;s "
                "own overall rating, from one to five stars; it changes, so read each record on Care Compare before you decide."),
}
HELD_OWN = {"assisted": [("/guides/licensed-assisted-living-evanston-idph-list/",
                          "guides/licensed-assisted-living-evanston-idph-list/index.html",
                          "Licensed assisted living in Evanston: the State&rsquo;s list")],
            # 26 Dec 2026 (ESCG worker ACQ-1841): the memory care visit questions, one printable page.
            "memory": [("/downloads/memory-care-visit-questions.pdf",
                        "downloads/memory-care-visit-questions.pdf",
                        "Questions to ask on a memory care visit, with the Illinois rule behind each (one-page PDF)")]}
INTRO_CARDS = {
    "assisted": "",
    "memory": "",
    "independent": " Each line below is what the community says about itself.",
    "nursing": (" Care Compare also puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed "
                "a resident or could have harmed residents; CMS&rsquo;s memo QSO-20-01-NH sets which citations count. "
                "Look for it on every record."),
    "affordable": ("Apartments with federal rent assistance for older people; one of the four also houses people with "
                   "disabilities. Ask each one whether it is taking applications and how its waiting list works."),
}
HELD_PUBLIC = {"assisted": ("idph", "The State&rsquo;s facility lookup (Illinois Department of Public Health)"),
               "memory": ("idph", "The State&rsquo;s facility lookup (Illinois Department of Public Health)"),
               "nursing": ("care_compare", "Medicare Care Compare (search Evanston, IL, and choose nursing homes)")}


def counts_for(comms, n):
    """The counts an introduction prints: all places of the kind, and for memory
    care the ones on each of the State's two records."""
    ltc = sum(1 for c in comms if c["kinds"].get("memory", {}).get("record") == "long term care")
    return {"n": n, "n_ltc": ltc, "n_al": sum(1 for c in comms if "memory" in c["kinds"]) - ltc}


def held_once(page, pattern, repl):
    out, n = re.subn(pattern, lambda m: repl, page, flags=re.S)
    assert n == 1, pattern[:60]
    return out


def build():
    d = json.load(io.open(DATA, encoding="utf-8"))
    read = d["read"]
    held = d.get("names_published") is not True
    comms = sorted(d["communities"], key=lambda c: c["name"].lower().replace("the ", "", 1) if c["name"].lower().startswith("the ") else c["name"].lower())
    n = len(comms)
    rec = {p["slug"]: p for p in json.load(io.open(RECORDS, encoding="utf-8"))["places"]} if not held else {}
    count = {k: sum(1 for c in comms if k in c["kinds"]) for k, _, _, _ in KINDS}

    chips = "\n".join('      <a class="kinds__chip" href="#%s">%s <span>%d</span></a>' % (anchor, short, count[k])
                      for k, anchor, _, short in KINDS)
    if held:
        chips = "\n".join('      <a class="kinds__chip" href="#%s">%s%s</a>'
                          % (anchor, short, (" <span>%d</span>" % count[k]) if k in HELD_N else "")
                          for k, anchor, _, short in KINDS if k in HELD_KINDS)
    sections = []
    for k, anchor, heading, _ in KINDS:
        if held:
            if k not in HELD_KINDS:
                continue
            links = []
            if k in HELD_PUBLIC:
                key, label = HELD_PUBLIC[k]
                links.append('<a href="%s" target="_blank" rel="noopener">%s</a>' % (d["sources"][key]["url"], label))
            for href, path, label in HELD_OWN.get(k, []):
                assert os.path.isfile(os.path.join("_dist", path)), path
                links.append('<a href="%s">%s</a>' % (href, label))
            for path, href, label in DEEPER[k]:
                if os.path.isfile(os.path.join("_dist", path)):
                    links.append('<a href="%s">%s</a>' % (href, label))
            assert links, k
            sections.append(
                '  <section class="kind" id="%s" aria-labelledby="%s-h">\n'
                '    <h2 class="kind__h" id="%s-h">%s%s</h2>\n'
                '    <p class="kind__intro">%s</p>\n'
                '    <ul class="res__list kind__lists">\n%s\n    </ul>\n'
                '  </section>' % (anchor, anchor, anchor, heading,
                                  (' <span class="kind__n">%d %s</span>' % (count[k], HELD_N[k])) if k in HELD_N else "",
                                  INTRO_HELD[k] % dict(counts_for(comms, count[k]), idph=read["idph"], cms=read["cms"]),
                                  "\n".join("      <li>%s</li>" % l for l in links)))
            continue
        fmt = dict(counts_for(comms, count[k]), idph=read["idph"], cms=read["cms"])
        intro = (INTRO_HELD[k] % fmt if k in INTRO_HELD else "") + INTRO_CARDS[k]
        links = []
        if k in HELD_PUBLIC:
            key, label = HELD_PUBLIC[k]
            links.append('<a href="%s" target="_blank" rel="noopener">%s</a>' % (d["sources"][key]["url"], label))
        links += ['<a href="%s">%s</a>' % (href, label) for href, path, label in HELD_OWN.get(k, [])]
        links += ['<a href="%s">%s</a>' % (href, label) for path, href, label in DEEPER[k]
                  if os.path.isfile(os.path.join("_dist", path))]
        if k == "assisted" and os.path.isfile(os.path.join("_dist", PRICES[0])):
            links.append('<a href="%s">%s</a>' % (PRICES[1], PRICES[2]))
        more = ""
        if links:
            more = ('    <details class="more more--wide">\n      <summary>%s</summary>\n'
                    '      <div class="more-body"><ul class="res__list">\n%s\n      </ul></div>\n    </details>\n'
                    % ("Check the public list, or read more" if k in HELD_PUBLIC else "Read more",
                       "\n".join("        <li>%s</li>" % l for l in links)))
        cards = "\n".join(card(k, c, read, rec) for c in comms if k in c["kinds"])
        extra = ""
        if k == "memory":
            extra = ('    <p class="kind__note">ALIYA of Evanston also describes memory care on its own site (read %s). Its State '
                     'record leaves the program field blank, so ask how its memory care is licensed.</p>\n' % read["own_sites"])
        if k == "assisted":
            shel = ["%s%s (%d beds)" % (c["name"], "*" if c.get("employer") or c.get("employer_group") else "", c["kinds"]["nursing"]["state"]["sheltered"])
                    for c in comms if c["kinds"].get("nursing", {}).get("state", {}).get("sheltered")]
            extra = ('    <p class="kind__note">Another State license covers personal care: sheltered care, which the law defines as '
                     'maintenance and personal care. Two Evanston records list it: %s. Ask which license covers the apartment '
                     'you are shown.</p>\n' % " and ".join(shel))
            assert len(shel) == 2, shel
        sections.append(
            '  <section class="kind" id="%s" aria-labelledby="%s-h">\n'
            '    <h2 class="kind__h" id="%s-h">%s <span class="kind__n">%d %s</span></h2>\n'
            '    <p class="kind__intro">%s</p>\n'
            '    <ul class="places">\n%s\n    </ul>\n%s%s'
            '  </section>' % (anchor, anchor, anchor, heading, count[k], HELD_N.get(k, "in Evanston"), intro, cards, extra, more))

    jsonld = {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": TITLE, "description": DESC, "url": "%s/%s/" % (SITE, SLUG),
        "inLanguage": "en-US", "isAccessibleForFree": True,
        "about": {"@type": "Thing", "name": "Senior living communities in Evanston, Illinois"},
        "author": {"@type": "Person", "name": "Joseph Gonzales",
                   "description": "Creator of Evanston Senior Care Guide, an independent educational resource for families near Evanston, Illinois."},
        "publishingPrinciples": SITE + "/sourcing/",
        "mainEntity": {"@type": "ItemList", "numberOfItems": n,
                       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c["name"].replace("&rsquo;", "'")}
                                           for i, c in enumerate(comms)]},
    }
    held_sources = ("idph", "cms", "care_compare", "medicare_abuse", "cms_abuse_icon", "hfs", "idph_life_care")
    src_items = "\n".join(
        '        <li>%s</li>' % (('<a href="%s" target="_blank" rel="noopener">%s</a>' % (s["url"], s["label"])) if s.get("url") else s["label"])
        for key, s in d["sources"].items() if not held or key in held_sources)

    page = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="robots" content="max-image-preview:large" />
<title>%(title)s | Evanston Senior Care Guide</title>
<meta name="description" content="%(desc)s" />
<meta name="theme-color" content="#001e44" />
<link rel="canonical" href="%(site)s/%(slug)s/" />
<meta property="og:title" content="%(title)s" />
<meta property="og:description" content="%(desc)s" />
<meta property="og:type" content="article" />
<meta property="og:url" content="%(site)s/%(slug)s/" />
<meta property="og:site_name" content="Evanston Senior Care Guide" />
<meta property="og:image" content="%(site)s/og-card.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Evanston Senior Care Guide: senior living communities in Evanston, by kind of care." />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="%(site)s/og-card.png" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,600;1,9..144,300&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="/styles.css" />
<script type="application/ld+json">
%(jsonld)s
</script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
%(nav)s
<main class="band" id="main">
  <div class="wrap hub">
    <p class="eyebrow"><a href="/">Evanston Senior Care Guide</a> &middot; Evanston communities</p>
    <h1 class="h2">Senior living in Evanston, Illinois: the communities, by kind of care</h1>
    <p class="hub__dek">%(n_word)s places with an Evanston address, with what the public record or the place&rsquo;s own site says and a link to its own contact page. Alphabetical, the same facts for every place of a kind, nothing ranked.</p>
    <nav class="kinds" aria-label="Kinds of care on this page">
%(chips)s
    </nav>
    <p class="hub__key">Not sure which kind of care fits? <a href="/#assessment">Six questions, about two minutes</a>. No name, no email and no phone number.</p>
    <p class="hub__key">Looking beyond Evanston too? <a href="/help/">See every licensed place that fits, in @@TOWN_COUNT@@ towns</a>, with the prices they publish.</p>
    <p class="hub__key">* %(said)s Ten Twenty Grove has the same operator. %(full)s</p>

%(sections)s

  <section class="kind" id="plan-your-visits" aria-labelledby="visits-h">
    <h2 class="kind__h" id="visits-h">Before you visit</h2>
    <p class="kind__intro">Ask each place three things before you go: whether it is taking new residents at the level of care you need, how long the wait is, and what the full monthly price includes. Then take the same questions to every visit.</p>
    <p><a class="btn btn--dark" href="/downloads/senior-living-tour-checklist.pdf" download="Senior-Living-Tour-Checklist.pdf">Download the one-page tour checklist</a></p>
    <p class="visit__fine"><a href="/downloads/senior-living-evanston-where-to-look.pdf" download="Senior-Living-in-Evanston-Where-to-Look.pdf">Where the public lists are, on one sheet</a>, to print or to hand to a family.</p>
    <p class="visit__fine"><a href="/downloads/check-a-place-yourself.pdf" download="Check-a-Place-Yourself.pdf">How to check a nursing home or assisted living yourself</a>: where each kind of place&rsquo;s public record is and how to read it, on one sheet.</p>
    <p class="visit__fine">A PDF to print. No email or sign-up. <a href="/#cost">What each kind of care costs in Illinois</a> &middot; <a href="/#paying-nav">Programs that may help pay</a></p>
  </section>

  <section class="res__block">
    <h2 class="res__h">How this list was made, and what is not on it</h2>
    <p>Assisted living comes from the State&rsquo;s licensing lookup, nursing homes from Medicare&rsquo;s own data, affordable apartments from HUD and the Housing Authority of Cook County, and independent living from each community&rsquo;s own site, because Illinois keeps no record of it. The State&rsquo;s Supportive Living list for Cook County names no Evanston setting.</p>
    <p>A place is listed when a record or its own site gives it an Evanston address. The assisted living and nursing home sections follow the State&rsquo;s and Medicare&rsquo;s lists in full as of the dates below. Independent living and affordable apartments have no single public list, so those sections hold the places found and checked so far and may not be complete. This page does not judge, score or recommend any place. If something here is wrong or missing, write to <a href="mailto:hello@evanstonseniorcareguide.com">hello@evanstonseniorcareguide.com</a>.</p>
    <ul class="res__list">
%(src_items)s
    </ul>
    <p class="visit__fine">State and Medicare records read %(both)s; communities&rsquo; own sites read %(own)s. Licenses, ratings, services and availability change; verify each directly. Educational information, not medical, legal or financial advice.</p>
    <p class="visit__fine"><a href="/sourcing/">How these guides are researched, written and checked</a></p>
  </section>
  </div>
</main>
<footer class="foot">
  <div class="wrap">
    <p class="foot__name">Evanston Senior Care Guide</p>
    <p>%(foot)s</p>
    <p class="foot__fine">These guides are educational and are not medical,
      legal or financial advice. Confirm anything that matters with the agency,
      plan or provider directly. <a class="foot__link" href="/privacy.html">Privacy
      notice</a> &middot; <a class="foot__link" href="/sourcing/#disclosure">Disclosure</a></p>
  </div>
</footer>

<script src="/nav.js"></script>
</body>
</html>
""" % {
        "title": TITLE, "desc": DESC, "site": SITE, "slug": SLUG, "nav": NAV,
        "jsonld": json.dumps(jsonld, indent=2, ensure_ascii=False),
        "n_word": {16: "Sixteen"}.get(n, str(n)), "chips": chips,
        "sections": "\n\n".join(sections), "src_items": src_items,
        "both": read["idph"] if read["idph"] == read["cms"] else "%s and %s" % (read["idph"], read["cms"]),
        "own": read["own_sites"],
        "foot": FOOT, "said": SAID, "full": FULL,
    }
    if held:
        page = page.replace(TITLE, TITLE_HELD).replace(DESC, DESC_HELD)
        page = held_once(page, r'<h1 class="h2">.*?</h1>',
                         '<h1 class="h2">Senior living in Evanston, Illinois: where to look, by kind of care</h1>')
        page = held_once(page, r'(?<=&middot; )Evanston communities(?=</p>)', 'Senior living in Evanston')
        page = held_once(page, r'<p class="hub__dek">.*?</p>',
                         '<p class="hub__dek">Four kinds of senior living. For each one: where the public list is, this '
                         'guide&rsquo;s own page on it for Evanston, and what to check before a visit. Nothing here is ranked.</p>')
        page = held_once(page, r'    <p class="hub__key">\* <strong>Disclosure:.*?</p>\n', '')
        page = held_once(page, r'<h2 class="res__h">How this list was made, and what is not on it</h2>.*?(?=\n    <ul class="res__list">\n        <li>)',
                         '<h2 class="res__h">How this page was made</h2>\n'
                         '    <p>The counts come from two public lists: the State&rsquo;s licensing lookup for assisted living, and '
                         'Medicare&rsquo;s own data for nursing homes. Illinois has no care license for independent living that this guide '
                         'could find, so no state list covers it; a community that sells a life care contract (an entrance fee '
                         'paired with personal, nursing or medical care) needs a permit from the Illinois Department of Public '
                         'Health, which its Life Care Program confirms on request. The '
                         'State&rsquo;s Supportive Living list for Cook County names no Evanston setting.</p>\n'
                         '    <p>This page does not judge, score or recommend any place. If something here is wrong, write to '
                         '<a href="mailto:hello@evanstonseniorcareguide.com">hello@evanstonseniorcareguide.com</a>.</p>')
        page = held_once(page, r'State and Medicare records read [^;<]*; communities&rsquo; own sites read [^.<]*\.',
                         'The State&rsquo;s record read %s; Medicare&rsquo;s data read %s.' % (read["idph"], read["cms"]))
        page = held_once(page, r'\s*"mainEntity": \{.*?\]\s*\}(?=\s*\})', '')
        page = held_once(page, r'("publishingPrinciples": "[^"]*"),', '"publishingPrinciples": "%s/sourcing/"' % SITE)
        for c in comms:
            name = c["name"]
            body = page[page.index("<main"):page.index("</main>")]
            assert name not in body, "held page names " + name
    os.makedirs(SLUG, exist_ok=True)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(page.replace(TOWNS_MARK, str(TOWN_COUNT)))
    print("wrote %s: %d communities; %s" % (OUT, n, ", ".join("%s %d" % (k, count[k]) for k, _, _, _ in KINDS)))


if __name__ == "__main__":
    build()
