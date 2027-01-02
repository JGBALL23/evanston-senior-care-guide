#!/usr/bin/env python3
"""Writes /senior-living-evanston/<slug>/index.html, one page per licensed
assisted living place in Evanston, from data/evanston-records.json.

What a page is:
- The State's license record of one place, field by field, the visits the
  State's record lists, whether a document is posted for each, and the steps
  that open it. Where the same community has a nursing home, Medicare's line
  for it.
- The same layout, the same fields and the same rules for every place. A
  sentence that depends on a field (a probationary license, a floating
  license, a last annual inspection more than a year old, no Alzheimer's
  Special Care Program) prints for every place whose record has it.

What it is not: no ranking, no score of its own, no adjective about a place,
no description of what inspectors found, no person's name, no tour link.

Run from the repository root, after tools/build_hub.py:
    python3 tools/build_records.py
Then python3 build-guides.py copies the pages to _dist (SHARED_ASSETS).
"""
import datetime, io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_hub as hub

DATA = os.path.join("data", "evanston-records.json")
PLACES = os.path.join("data", "evanston-communities.json")
LOOKUP = "https://llcs.dph.illinois.gov/s/facility-lookup"
WHY = {"annual": "yearly licensing inspection", "complaint": "complaint investigation",
       "incident": "incident the place reported",
       # 28 Dec 2026: two more survey types the lookup lists outside Evanston, in its own words.
       "special": "licensure special survey", "desk": "licensure desk audit"}
HELP = os.path.join("data", "help-places.json")
PRINTED = os.path.join("data", "printed-prices.json")
# 28 Dec 2026 (work order P1, part 2): the starting price each place prints, in the words of /senior-living-prices/
# (tools/build_prices.mjs), with its date and its page, the sentence that it is not the total cost, and one link to /help/.
NOT_TOTAL = ("A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest "
             "apartment and often before care.")
POSTED = {"report": "State report", "plan": "the place&rsquo;s plan of correction"}
UNIT = [("permanent", "permanent"), ("floating", "floating"),
        ("alzheimers", "Alzheimer&rsquo;s"), ("independent", "independent")]


def date(s):
    return datetime.datetime.strptime(s, "%d %B %Y")


def cap(s):
    return s[0].upper() + s[1:]


def join(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def units(u):
    some = ["%d %s" % (u[k], label) for k, label in UNIT if u[k]]
    zero = [label for k, label in UNIT if u[k] == 0]
    blank = [label for k, label in UNIT if u[k] is None]
    out = cap(join(some)) + "."
    if zero:
        out += " %s: 0." % cap(join(zero))
    if blank:
        out += " The record leaves %s blank." % join(blank)
    return out


def last_annual(p):
    return next((v["ended"] for v in p["visits"] if "annual" in v["why"]), None)


def visit_row(v):
    why = cap("; ".join(WHY[k] for k in v["why"])) if v["why"] else "The record gives no survey type"
    posted = cap(" and ".join(POSTED[k] for k in v["posted"])) if v["posted"] else "Nothing posted"
    return ('        <tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (v["ended"], why, posted))


def disclosure():
    """The same sentence on every record page; the full disclosure is one tap away."""
    return "%s %s" % (hub.SAID, hub.FULL)


def usd(n):
    return "${:,}".format(n)


def words_iso(s):
    return datetime.datetime.strptime(s, "%Y-%m-%d").strftime("%-d %B %Y")


def fits(p, care):
    """The same rule as fits() in netlify/functions/help-answer.mjs."""
    if care == "memory":
        return p.get("program") == "Yes" or bool(p.get("memory_elsewhere"))
    u = p["units"]
    if p.get("kind") == "sheltered":
        return not p.get("memory_only")
    return (u.get("permanent") or 0) + (u.get("floating") or 0) > 0 or bool(p.get("sheltered"))


def starting(x):
    return "from %s%s%s" % (usd(x[0]), "" if len(x) > 2 and x[2] == "" else " a month", " (%s)" % x[1] if x[1] else "")


def independent(x):
    if x.get("fee"):
        return "entrance fee from %s (%s). It also has a monthly fee, amount not printed" % (usd(x["fee"]), x["note"])
    if x.get("from"):
        return "from %s%s%s" % (usd(x["from"]), " " + x["period"] if x.get("period") else "",
                                " (%s)" % x["note"] if x.get("note") else "")
    return "an entrance fee and a monthly fee, no amount printed" if x.get("entrance") else "no price printed"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;").replace("'", "&rsquo;")


def price_section(name, help_places, printed):
    """The lines of the place's card on /senior-living-prices/, built by the same rules as tools/build_prices.mjs."""
    p = next(x for x in help_places if x["name"] == name)
    if name == "Westminster Place":
        # The worker that built this section shows no Westminster Place price (its rules); the author works there.
        return """

  <section class="kind" id="price" aria-labelledby="price-h">
    <h2 class="kind__h" id="price-h">The starting price it prints</h2>
    <p class="kind__intro">This page shows no figure for it (see the disclosure above). Its own site is the place to read its prices.</p>
    <p class="kind__note">%s <a href="/senior-living-prices/">The starting price every place near Evanston prints</a></p>
    <p class="place__acts"><a class="place__go" href="%s" target="_blank" rel="noopener" data-own-site>Its own site <span aria-hidden="true">&#8599;</span></a>%s</p>
    <p class="kind__intro"><a href="/help/">See every licensed place that fits, in @@TOWN_COUNT@@ towns</a></p>
  </section>""" % (NOT_TOTAL, (p.get("price") or {}).get("url") or p["contact"],
                    ('\n      <a class="place__go" href="%s" target="_blank" rel="noopener" data-own-site>Its independent living floor plans '
                     'and pricing page <span aria-hidden="true">&#8599;</span></a>' % printed["independent"][name]["url"])
                    if printed["independent"].get(name) else "")
    pr = p.get("price") or {}
    lines = []
    if fits(p, "assisted"):
        lines.append(("Assisted living", starting(pr["assisted"]) if pr.get("assisted") else "no price printed"))
    if fits(p, "memory"):
        lines.append(("Memory care", starting(pr["memory"]) if pr.get("memory") else "no price printed"))
    ind = printed["independent"].get(name)
    if ind:
        lines.append(("Independent living", independent(ind)))
    elif any("independent" in c for c in p.get("campus") or []):
        lines.append(("Independent living", "no price printed"))
    if pr.get("fee"):
        lines.append(("Community service fee", "%s for assisted living and memory care" % usd(pr["fee"])))
    if pr.get("other"):
        lines.append(("Without naming the kind", "rates starting at %s" % usd(pr["other"])))
    if ind and ind.get("care_included"):
        # 28 Dec 2026 (packet A3): what the place's own page says an entrance-fee contract includes, in its words' scope.
        lines.append(("With an entrance-fee contract", ind["care_included"]))
    pages = []
    for u in [pr.get("url"), ind and ind.get("url"), ind and ind.get("care_url")]:
        if u and u not in pages:
            pages.append(u)
    month = (any(pr.get(k) and len(pr[k]) > 2 and pr[k][2] == "" for k in ("assisted", "memory")) or bool(pr.get("other"))
             or bool(ind and ind.get("from") and not ind.get("period")))
    read = words_iso(pr.get("read") or p["read"])
    # Reader check of #590: a label says the page holds a price only where it prints one.
    care_price = any(pr.get(k) for k in ("assisted", "memory", "other", "fee"))
    ind_price = bool(ind and (ind.get("fee") or ind.get("from")))
    def label(i):
        if len(pages) == 1:
            return "The page it was read on" if (care_price or ind_price) else "Its own site"
        if ind and ind.get("care_url") and pages[i] == ind["care_url"]:
            return "Its page on how its pricing works"
        if i:
            return "The page with its independent living price" if ind_price else "The page on its independent living"
        return "The page with its care prices" if care_price else "Its own site"
    links = "\n      ".join('<a class="place__go" href="%s" target="_blank" rel="noopener" data-own-site>%s '
                            '<span aria-hidden="true">&#8599;</span></a>' % (u, label(i)) for i, u in enumerate(pages))
    return """

  <section class="kind" id="price" aria-labelledby="price-h">
    <h2 class="kind__h" id="price-h">The starting price it prints</h2>
    <p class="kind__intro">%s</p>
    <p class="kind__note">%s%s %s <a href="/senior-living-prices/">The starting price every place near Evanston prints</a></p>
    <p class="place__acts">%s</p>
    <p class="kind__intro"><a href="/help/">See every licensed place that fits, in @@TOWN_COUNT@@ towns</a></p>
  </section>""" % ("<br />\n      ".join("%s: %s" % (k, esc(v)) for k, v in lines),
                   ("Starting prices as its own site prints them, read %s." % read) if pages else ("Looked for on %s." % read),
                   " Its page does not say &ldquo;a month&rdquo;." if month else "", NOT_TOTAL, links)


def build_one(p, c, d, others, nav, price="", title=None, desc_more=""):
    read = dict(d["read"])
    # 2 Jan 2027 (ESCG worker ACQ-2118): a place read on another day than the file's other places carries its own
    # dates in read_dates, and its page says that day.
    read.update(p.get("read_dates") or {})
    name = c["name"]
    slug = "%s/%s" % (hub.SLUG, p["slug"])
    # title and desc_more are given only by build() below, for the Evanston pages. tools/build_towns.py (draft #591)
    # calls build_one without them and rewrites the default title itself, so the default stays as it was.
    title = title or "%s: State License and Inspection Record" % name
    desc = ("What Illinois&rsquo;s public record shows for %s in Evanston: its license, its licensed units, the "
            "State&rsquo;s inspection dates and how to open each report%s." % (name, desc_more))
    last = last_annual(p)

    rows = [("License", "%s, %s to %s" % (p["license"], p["from"], p["to"])),
            ("License holder", p["licensee"]),
            ("Name on the record", p["record_name"]),
            ("Address on the record", "%s, Evanston" % p["address"]),
            ("Units on the record", units(p["units"])),
            ("Alzheimer&rsquo;s Special Care Program", p["program"]),
            ("Last yearly inspection on the record", last or "None since %s" % d["visits_from"])]
    glance = "\n".join("      <div><dt>%s</dt><dd>%s</dd></div>" % r for r in rows)

    notes = []
    if p["license"] == "Probationary":
        notes.append("<strong>Probationary</strong> here means a new license holder. Illinois lists a change of ownership "
                     "among the reasons it issues a 120-day license, reviews the place in the last 30 days, and then "
                     "issues a regular license if the place meets the rules. The visits below that ended before %s were "
                     "made under the earlier holder." % p["from"]
                     # 28 Dec 2026 (reader packet ops/reviews/town-record-pages-591.md, A1): 77 Ill. Adm. Code 295.800(d).
                     + " If the State finds the place does not yet meet the rules but has made substantial progress, it "
                     "may issue one more probationary license of up to 120 days. Check which kind follows this one.")
    elif p.get("holder_since"):
        # 28 Dec 2026 (packet A2): the same rule for a place whose record shows a new holder but whose license is now
        # a regular one. The field decides, not the page: holder_since is the first day of the current holder's first
        # license on the record; second_probationary says the record lists a second probationary license.
        notes.append("<strong>New license holder.</strong> The record shows the current holder&rsquo;s first license from "
                     "%s, a probationary one: Illinois lists a change of ownership among the reasons it issues a 120-day "
                     "license.%s It now holds a regular license. The visits below that ended before %s were made under "
                     "the earlier holder." % (p["holder_since"],
                     (" The State then issued a second probationary license, which Illinois allows once when a place does "
                      "not yet meet the rules but has made substantial progress.") if p.get("second_probationary") else "",
                     p["holder_since"]))
    if p["units"]["floating"]:
        notes.append("<strong>Floating</strong> means the license covers a set number of apartments and can move from one "
                     "apartment to another, so a resident may be able to start assisted living services without moving. "
                     "Those services may be given only in an apartment that is licensed at the time: ask about the one "
                     "you are shown.")
    if p["program"] != "Yes" and (p.get("nursing_home") or {}).get("state", {}).get("program") == "Yes":
        notes.append("<strong>Memory care.</strong> The State&rsquo;s assisted living record lists no Alzheimer&rsquo;s Special "
                     "Care Program here. Its long term care record, the nursing home&rsquo;s, lists one. Ask which license "
                     "covers the apartment or room you are shown.")
    elif p["program"] != "Yes" and c.get("own_site_memory_care"):
        notes.append("<strong>Memory care.</strong> The community&rsquo;s own site also describes memory care (read %s). The "
                     "State&rsquo;s assisted living record lists no Alzheimer&rsquo;s Special Care Program here, so ask which "
                     "license its memory care is under." % read["own_sites"])
    if not last and p.get("no_annual_on_record"):
        # 28 Dec 2026 (packet A4): the Surveys tab lists no yearly inspection at all, not only none since visits_from.
        notes.append("<strong>Yearly inspection.</strong> Illinois calls for a visit to every assisted living place each "
                     "year. The record lists no yearly inspection at all, so ask when the last one was.")
    elif not last:
        notes.append("<strong>Yearly inspection.</strong> Illinois calls for a visit to every assisted living place each "
                     "year. The record lists no yearly inspection since %s, so ask when the last one was." % d["visits_from"])
    elif (date(read["idph"]) - date(last)).days > 366:
        notes.append("<strong>Yearly inspection.</strong> Illinois calls for a visit to every assisted living place each "
                     "year. The record shows no yearly inspection after %s, so ask whether there has been a later one."
                     % last)
    notes = "".join('\n    <p class="kind__intro">%s</p>' % n for n in notes)

    twin = {"earlier": (" Two entries carry this name: the current license and an earlier holder&rsquo;s. Choose the one "
                        "whose status is Active."),
            "nursing": (" Its nursing home has its own entry with the same name. Choose the one whose type is Assisted "
                        "Living/Shared Housing Establishment.")}.get(p.get("same_name"), "")

    nursing = ""
    n = p.get("nursing_home")
    if n and not n.get("ccn"):
        nursing = """

  <section class="kind" id="nursing-home" aria-labelledby="nh-h">
    <h2 class="kind__h" id="nh-h">The nursing home at the same community</h2>
    <p class="kind__intro">It has a separate State license and its own entry in the State&rsquo;s lookup. Ask the community for its nursing home&rsquo;s name, so you can open its record on Medicare Care Compare.</p>
  </section>"""
        n = None
    elif n:
        nursing = """

  <section class="kind" id="nursing-home" aria-labelledby="nh-h">
    <h2 class="kind__h" id="nh-h">The nursing home at the same community</h2>
    <p class="kind__intro">It has a separate State license%s and its own entry in the State&rsquo;s lookup.%s</p>
    <p class="kind__intro">Medicare&rsquo;s overall rating: %d of 5. %d certified beds%s. Last standard health inspection: %s. <a href="https://www.medicare.gov/care-compare/details/nursing-home/%s" target="_blank" rel="noopener">Open its record on Medicare Care Compare <span aria-hidden="true">&#8599;</span></a></p>
    <p class="kind__intro">Care Compare puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident or could have harmed residents. Under CMS&rsquo;s rule (memo QSO-20-01-NH), that means harm found on its latest standard inspection or a complaint inspection in the past 12 months, or possible harm found both on its latest standard inspection or a complaint inspection in the past 12 months and on the one before it or a complaint inspection in the 12 months before that. Look for it on every nursing home&rsquo;s record.</p>
  </section>""" % ((", for %s beds," % join(hub.beds(n["state"]).split(", "))) if n["state"].get("skilled") is not None else "",
                    (" Sheltered care is another kind of State license: the law defines it as maintenance and personal care. "
                     "Ask which license covers the apartment you are shown.") if n["state"]["sheltered"] else "",
                    n["rating"], n["beds"], ", Medicare only" if n["medicare_only"] else "", n["last_inspection"], n["ccn"])

    contact = ('<a class="place__go" href="%s" target="_blank" rel="noopener" data-own-site>%s <span aria-hidden="true">&#8599;</span></a>'
               % (c["contact"]["url"], c["contact"]["label"]))
    others = "\n".join('      <li><a href="/%s/%s/">%s</a></li>' % (hub.SLUG, s, nm) for s, nm in others)

    src = [("Illinois Department of Public Health, Facility Lookup, read %s" % read["idph"], LOOKUP)]
    if n:
        src.append(("Medicare (CMS), nursing home Provider Information of %s, read %s" % (read["cms_data"], read["cms"]),
                    "https://data.cms.gov/provider-data/dataset/4pq5-n9py"))
        src.append(("Medicare.gov, Preventing abuse in nursing homes",
                    "https://www.medicare.gov/care-compare/resources/nursing-home/preventing-abuse"))
        src.append(("CMS, the consumer alert icon for abuse citations",
                    "https://www.cms.gov/Medicare/Provider-Enrollment-and-Certification/SurveyCertificationGenInfo/Downloads/QSO-20-01-NH.pdf"))
    src.append(("77 Ill. Adm. Code 295.1070, the yearly visit", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950A10700R.html"))
    src.append(("77 Ill. Adm. Code 295.2050, reporting incidents", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20500R.html"))
    src.append(("77 Ill. Adm. Code 295.1050, the types of violation", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950A10500R.html"))
    if n and n["state"]["sheltered"]:
        src.append(("210 ILCS 45/1-124, sheltered care", "https://ftp.ilga.gov/ILCS/Ch%200210/Act%200045/021000450K1-124.html"))
    if p["license"] == "Probationary" or p.get("holder_since"):
        src.append(("77 Ill. Adm. Code 295.800, probationary license", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950A08000R.html"))
    if p["units"]["floating"]:
        src.append(("210 ILCS 9/32, floating license", "https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K32.html"))
    src = "\n".join('      <li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, t) for t, u in src)

    plain = lambda t: re.sub(r"&rsquo;", "'", t)
    url = "%s/%s/" % (hub.SITE, slug)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": plain(title), "description": plain(desc), "url": url,
          "inLanguage": "en-US", "isAccessibleForFree": True,
          "dateModified": date(read["idph"]).strftime("%Y-%m-%d"),
          "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Evanston Senior Care Guide", "item": hub.SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Senior living in Evanston", "item": "%s/%s/" % (hub.SITE, hub.SLUG)},
              {"@type": "ListItem", "position": 3, "name": plain(name), "item": url}]},
          "author": {"@type": "Person", "name": "Joseph Gonzales",
                     "description": "Creator of Evanston Senior Care Guide, an independent educational resource for families near Evanston, Illinois."},
          "publishingPrinciples": hub.SITE + "/sourcing/",
          # 28 Dec 2026 (work order P2): the place as the page shows it, nothing more (check-guides.js compares each value).
          "about": {"@type": "Place", "name": plain(name),
                    "address": {"@type": "PostalAddress", "streetAddress": p["address"], "addressLocality": "Evanston"},
                    "url": c["contact"]["url"]}}

    return PAGE % {
        "title": title, "desc": desc, "site": hub.SITE, "slug": slug, "hub": hub.SLUG, "nav": nav,
        "jsonld": json.dumps(ld, indent=2, ensure_ascii=False), "name": name, "read": read["idph"],
        "disclosure": disclosure(), "glance": glance, "notes": notes, "from": d["visits_from"],
        "visits": "\n".join(visit_row(v) for v in p["visits"]),
        "unposted": UNPOSTED if any(not v["posted"] for v in p["visits"]) else "", "lookup": LOOKUP, "type_in": p["type_in"], "twin": twin,
        "price": price, "nursing": nursing, "contact": contact, "others": others, "src": src}


# Printed where the table has such a row, for every place alike.
UNPOSTED = ("\n    <p class=\"kind__note\">&ldquo;Nothing posted&rdquo; means the record shows no document for that visit. "
            "It does not say what was found.</p>")

PAGE = """<!DOCTYPE html>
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
    <p class="eyebrow"><a href="/">Evanston Senior Care Guide</a> &middot; <a href="/%(hub)s/">Senior living in Evanston</a></p>
    <h1 class="h2">%(name)s: State license and inspection record</h1>
    <p class="hub__dek">What Illinois&rsquo;s public record shows for this assisted living community, and how to open each inspection report yourself. Read on %(read)s.</p>
    <p class="hub__key">%(disclosure)s</p>

  <section class="kind" id="license" aria-labelledby="license-h">
    <h2 class="kind__h" id="license-h">The license</h2>
    <dl class="rec">
%(glance)s
    </dl>%(notes)s
  </section>%(price)s

  <section class="kind" id="visits" aria-labelledby="visits-h">
    <h2 class="kind__h" id="visits-h">The State&rsquo;s visits</h2>
    <p class="kind__intro">Every visit the record lists since %(from)s, newest first, shown the same way for every place. What inspectors found is in each report: open it below. The number of visits is not a score: the State makes an unannounced visit to every place each year, a place must report a serious incident within 24 hours, and a report or a complaint can bring another visit.</p>
    <table class="visits">
      <thead><tr><th scope="col">Visit ended</th><th scope="col">Why the State came</th><th scope="col">Posted on the State&rsquo;s site</th></tr></thead>
      <tbody>
%(visits)s
      </tbody>
    </table>%(unposted)s
  </section>

  <section class="kind" id="open-a-report" aria-labelledby="open-h">
    <h2 class="kind__h" id="open-h">Open a report yourself</h2>
    <ol class="res__list">
      <li>Open <a href="%(lookup)s" target="_blank" rel="noopener">the State&rsquo;s facility lookup</a>.</li>
      <li>Under Facility Name, type &ldquo;%(type_in)s&rdquo; and choose the name from the list that appears. Do not press Search with part of a name: it answers &ldquo;No Results!&rdquo; even for a licensed place.%(twin)s</li>
      <li>Open the Surveys tab. &ldquo;View 2567&rdquo; is the State&rsquo;s report. &ldquo;View 2567/POC&rdquo; opens the place&rsquo;s plan of correction, for some visits together with the State&rsquo;s report.</li>
    </ol>
    <p class="kind__note">A report either says the place was in compliance on that visit or sets out each rule it did not meet. The State&rsquo;s rule defines three types of violation: Type 1 is severe harm or death, or a strong chance of severe harm; Type 2 is harm, or a strong chance of harm; Type 3 is a significant negative effect on how services are delivered. <a href="/guides/check-illinois-inspection-records/">How to read an Illinois inspection record</a></p>
  </section>%(nursing)s

  <section class="kind" id="ask" aria-labelledby="ask-h">
    <h2 class="kind__h" id="ask-h">What the record cannot tell you</h2>
    <p class="kind__intro">Price, open apartments, staffing at night and how a finding was put right are not on it. Four questions for a visit:</p>
    <ul class="res__list">
      <li>May we read your latest State report and your plan of correction?</li>
      <li>Is the apartment you are showing us licensed for assisted living today?</li>
      <li>What does the full monthly price include, and what makes it go up?</li>
      <li>What would make a resident have to move out, and with how much notice?</li>
    </ul>
    <p class="place__acts">%(contact)s
      <a class="place__go" href="/downloads/senior-living-tour-checklist.pdf" download="Senior-Living-Tour-Checklist.pdf">The one-page tour checklist (PDF)</a></p>
  </section>

  <section class="kind" id="others" aria-labelledby="others-h">
    <h2 class="kind__h" id="others-h">The other licensed assisted living in Evanston</h2>
    <p class="kind__intro">Alphabetical, each with the same page. <a href="/%(hub)s/">Every kind of senior living in Evanston</a></p>
    <ul class="res__list">
%(others)s
    </ul>
  </section>

  <section class="res__block">
    <h2 class="res__h">Sources</h2>
    <ul class="res__list">
%(src)s
    </ul>
    <p class="visit__fine">Records change; the State&rsquo;s lookup is always the current one. A place is not judged, scored or recommended here. If something is wrong or out of date, write to <a href="mailto:hello@evanstonseniorcareguide.com">hello@evanstonseniorcareguide.com</a>. Educational information, not medical, legal or financial advice.</p>
    <p class="visit__fine"><a href="/sourcing/">How these guides are researched, written and checked</a></p>
  </section>
  </div>
</main>
<footer class="foot">
  <div class="wrap">
    <p class="foot__name">Evanston Senior Care Guide</p>
    <p>Evanston Senior Care Guide is an independent educational resource
      and currently receives no referral fees or commissions.</p>
    <p class="foot__fine">These guides are educational and are not medical,
      legal or financial advice. Confirm anything that matters with the agency,
      plan or provider directly. <a class="foot__link" href="/privacy.html">Privacy
      notice</a> &middot; <a class="foot__link" href="/sourcing/#disclosure">Disclosure</a></p>
  </div>
</footer>

<script src="/nav.js"></script>
</body>
</html>
"""


def prints_care_price(name, help_places):
    """True when the place's card on /senior-living-prices/ prints an assisted living or memory care price."""
    pr = next(x for x in help_places if x["name"] == name).get("price") or {}
    return bool(pr.get("assisted") or pr.get("memory"))


def record_title(name, priced):
    """29 Dec 2026 (work order P1, part 4, as on the town pages of #591): the title carries the place's name, the
    town and the words a family types. "Starting Price" only where the page prints a care price."""
    town = "" if "Evanston" in name else ", Evanston"
    return "%s%s: Assisted Living License, Inspections and Starting Price" % (name, town) if priced else \
        "%s%s: Assisted Living License and Inspections" % (name, town)


def build():
    d = json.load(io.open(DATA, encoding="utf-8"))
    comms = {c["slug"]: c for c in json.load(io.open(PLACES, encoding="utf-8"))["communities"]}
    help_places = json.load(io.open(HELP, encoding="utf-8"))
    printed = json.load(io.open(PRINTED, encoding="utf-8"))
    nav = hub.NAV.replace(' aria-current="page"', "")
    key = lambda s: re.sub(r"^The ", "", comms[s]["name"]).lower()
    order = sorted((p["slug"] for p in d["places"]), key=key)
    # Every licensed place has a page, or none has: the pages go out together.
    assert set(order) == {s for s, c in comms.items() if "assisted" in c["kinds"]}, order
    for p in d["places"]:
        others = [(s, comms[s]["name"]) for s in order if s != p["slug"]]
        out = os.path.join(hub.SLUG, p["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        name = comms[p["slug"]]["name"]
        c = dict(comms[p["slug"]])
        # 29 Dec 2026, reader check of #599: the record page's button is the place's own information request. The Evanston
        # list may cite another page of the place's site for its own line (data/evanston-communities.json, 6fd4fb3); where
        # that cited page is the bare home page and the request for help holds a contact page, the record page keeps that one.
        hc = next((x.get("contact") for x in help_places if x["name"] == name), None)
        own = (c.get("contact") or {}).get("url") or ""
        if hc and hc != own and re.sub(r"^https?://[^/]+", "", own) in ("", "/"):
            c["contact"] = {"url": hc, "label": "Its own information request page"}
        extra = {}
        # Westminster Place's page keeps its title and description: how it is presented is not changed here.
        if name != "Westminster Place":
            priced = prints_care_price(name, help_places)
            extra = {"title": record_title(name, priced),
                     "desc_more": ", and the starting price its own site prints" if priced else ""}
        io.open(out, "w", encoding="utf-8", newline="\n").write(build_one(p, c, d, others, nav,
                                                                            price_section(name, help_places, printed),
                                                                            **extra).replace(hub.TOWNS_MARK, str(hub.TOWN_COUNT)))
        print("wrote", out)


if __name__ == "__main__":
    build()
