#!/usr/bin/env python3
"""verify_funnel.py: the journey from a first email to a family's inquiry, by what the email did.

Why (the owner, 24 Dec 2026): "Test different approaches, measure the entire journey from first contact to
qualified visitor and inquiry, and independently scale what produces meaningful results."

Reads what the records already hold and changes nothing: ops/state.json (every email, answer and bounce),
ops/growth.json (the class of each item) and ops/cloud.json (visits per ref tag and per day, as the monitoring
passes stored them: totals only). Counts only; no address, name or person is printed, so the output is safe for
this public repository. A reply is matched to its email by the reply's tag, then by the organisation's domain
hash; never by the minute it was sent.

Usage (from the root of a checkout of ops/operator-state):
  python3 -I ops/operator/verify_funnel.py                 the table by approach and the journey's totals
  python3 -I ops/operator/verify_funnel.py --since 2026-12-28   only emails sent from that day
  python3 -I ops/operator/verify_funnel.py --list VERIFY-LINE   each email of one approach, answered or not
  python3 -I ops/operator/verify_funnel.py --json
  python3 -I ops/operator/verify_funnel.py --by-organisation [--json]   one row per organisation that answered and is
      not closed: first email's approach and day, hours to the answer, what the answer did, whether we answered,
      the next prepared item and its day, its watched page, visits on its tags (organisations only, never a person)
What the lesson is and how it is applied: ops/strategy/lessons/2026-12-24-verification-led-acquisition.md
"""
import json, os, re, sys, collections, datetime as dt, statistics, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tagrecord   # one definition of a tag, of a landing and of '28 days' for every report

def approach(kind):
    k = (kind or '').lower()
    fu = ('follow-up' in k or 'follow up' in k or 'corrected re-send' in k)
    if 'verify frame for a new listing' in k or 'may we list' in k: a = 'VERIFY-NEW-LISTING'
    elif 'verify' in k or 'is our line' in k or 'one quoted line of ours' in k or 'question about one line of ours' in k or 'quoting one line of ours' in k: a = 'VERIFY-LINE'
    elif "own page" in k and ('question' in k or 'one line about' in k): a = 'OWN-PAGE-QUESTION'
    elif 'version d' in k or 'may i send' in k: a = 'PERMISSION-ASK'
    elif re.search(r'linked version|version [abc]\b|own text|offer|sheet|planner|statewide lines|printable|newsletter item|reader note|registry batch|one tagged link|ranked page', k): a = 'OFFER'
    elif 'question' in k: a = 'OPEN-QUESTION'
    else: a = 'OTHER'
    return ('FOLLOW-UP: ' if fu else '') + a

def outcome(kind):
    k = kind or ''
    lo = k.lower()
    if re.search(r'\bNO\b', k) or 'no thanks' in lo or 'closed for good' in lo or 'opt' in lo and 'out' in lo: return 'no'
    if 'correction' in lo or 'out of date' in lo or 'inaccurate' in lo or 'does not take' in lo or 'not yet open' in lo: return 'correction'
    if 'addition' in lo or 'can be added' in lo or 'also write' in lo or 'also send' in lo or 'a step' in lo or 'its senior services number' in lo: return 'addition'
    if re.search(r'is (still )?correct|looks good|is right|are right|stands|information on the website is correct', lo): return 'confirmed'
    if 'invit' in lo or 'asked to be listed' in lo or 'placement' in lo or 'record' in lo and 'live' in lo: return 'invited or listed us'
    if re.search(r'share|keep|update|resource to have|on hand|interested|yes', lo): return 'will share or keep'
    if re.search(r'unsure|not sure|know more|asked|question|after the holidays|later', lo): return 'asked or deferred'
    return 'thanks or other'

def t(s):
    try: return dt.datetime.strptime(s[:16], '%Y-%m-%dT%H:%M')
    except Exception: return None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--json', action='store_true'); ap.add_argument('--since'); ap.add_argument('--list'); ap.add_argument('--by-organisation', action='store_true'); ap.add_argument('--by-thread', action='store_true')
    ap.add_argument('--state', default='ops/state.json'); ap.add_argument('--growth', default='ops/growth.json'); ap.add_argument('--cloud', default='ops/cloud.json')
    a = ap.parse_args()
    st = json.load(open(a.state, encoding='utf-8')); g = json.load(open(a.growth, encoding='utf-8'))
    try: cloud = json.load(open(a.cloud, encoding='utf-8'))
    except Exception: cloud = {}
    per_tag = (cloud.get('metrics') or {}).get('per_tag') or {}
    # 26 Dec 2026 (audit session, on the owner's question why no organisation showed a tagged visit).
    # metrics.per_tag holds the CURRENT monitoring window only, and its field is 'genuine_visitors'; the sum by
    # organisation read 'genuine_visits' over it, so it printed 0 for everyone, on any day. The record of earlier days
    # is the daily rows: tags_active where a row carries it (ACQ-1820), else the tags its note names beside a landing.
    # A landing on a tag is not proof of a family: a tag on an email link cannot tell the office that received the
    # email from a family it was passed to. Tags on a sheet, a desk card or a listed link are the ones a family uses.
    # 26 Dec 2026, later: the tags and their landings come from tagrecord.py, the single definition. The fixed list of
    # prefixes that stood here could not see fd- (the link an organisation passes on) or fb- (a post), so those tags
    # would have read "no landing" for ever.
    known = tagrecord.registry(g, st, cloud)
    tag_days = {tg: set(d) for tg, d in tagrecord.landings((cloud.get('scoreboard') or {}).get('daily') or [], known, tagrecord.read_ledger()).items()}
    cls = {}; var = {}
    for x in g.get('ready', []):
        if isinstance(x, dict) and x.get('tag'):
            cls[x['tag']] = x.get('class')
            # 29 Dec 2026 (ACQ-2023, work order T1): the form of a prepared text, 'short-question' or 'as-written',
            # set on the growth item so that answers can be counted by form.
            if x.get('variant'): var[x['tag']] = x['variant']
    A = st['actions']
    # 26 Dec 2026 (audit, correcting ACQ-1837 of the same day): an email that was sent has a send time. The one
    # 'completed' email action without one (P-G4) says in its own note "no drafts, nothing sent", so it is not a send.
    # Actions like it are counted apart and printed, never added to the emails and never dropped in silence.
    E = [x for x in A if x.get('type') == 'email' and x.get('status') == 'completed' and x.get('utc') and (not a.since or x['utc'] >= a.since)]
    NO_TIME = [x.get('id') for x in A if x.get('type') == 'email' and x.get('status') == 'completed' and not x.get('utc')]
    for e in E: e['_ap'] = approach(e.get('kind')); e['_t'] = t(e.get('utc')); e['_cls'] = cls.get(e.get('tag'))
    bounced = {x.get('tag') for x in A if x.get('type') == 'bounce'}
    P = [x for x in A if x.get('type') == 'reply' and x.get('utc') and (not a.since or x['utc'] >= a.since)]
    AUTO = [x for x in A if x.get('type') == 'auto_reply']
    OURS = [x for x in A if x.get('type') == 'email_reply' or (x.get('type') == 'email' and x['id'].startswith('A-'))]
    by_tag = collections.defaultdict(list); by_dom = collections.defaultdict(list)
    for e in E:
        by_tag[e.get('tag')].append(e); by_dom[e.get('domain_sha256')].append(e)
    rows = collections.defaultdict(lambda: dict(sent=0, bounced=0, answered=0, hours=[], out=collections.Counter(), we_answered=0, tags=set(), visits=0, steps=0, tagged=0, landed=set(), ldays=0))
    answered_email = {}
    unmatched = 0; unmatched_threads = set()
    for p in P:
        pt = t(p['utc']); cand = [e for e in by_tag.get(p.get('tag'), []) if e['_t'] and pt and e['_t'] <= pt]
        if not cand: cand = [e for e in by_dom.get(p.get('domain_sha256'), []) if e['_t'] and pt and e['_t'] <= pt]
        if not cand: unmatched += 1; unmatched_threads.add(p.get('tag')); continue
        e = max(cand, key=lambda z: z['_t'])
        if e['id'] in answered_email: continue           # one answer counted per email
        answered_email[e['id']] = p
    for e in E:
        r = rows[e['_ap']]; r['sent'] += 1; r['tags'].add(e.get('tag'))
        if e.get('tag') in bounced: r['bounced'] += 1
        p = answered_email.get(e['id'])
        if p:
            r['answered'] += 1; r['out'][outcome(p.get('kind'))] += 1
            h = (t(p['utc']) - e['_t']).total_seconds() / 3600.0
            if h >= 0: r['hours'].append(h)
            if any((o.get('in_reply_to') == p.get('tag') or o.get('tag', '').startswith(p.get('tag', '~'))) and o.get('utc', '') >= p['utc'] for o in OURS) or any(o.get('domain_sha256') == p.get('domain_sha256') and o.get('utc', '') >= p['utc'] for o in OURS): r['we_answered'] += 1
        if tag_days.get(e.get('tag')) and e.get('tag') not in r['landed']:
            r['landed'].add(e.get('tag')); r['ldays'] += len(tag_days[e.get('tag')])
        v = per_tag.get(e.get('tag'))
        if isinstance(v, dict):
            r['tagged'] += 1
            r['visits'] += int(v.get('genuine_visits') or v.get('visits') or v.get('genuine_visitors') or 0)
            r['steps'] += sum(int(v.get(k) or 0) for k in ('checklist_opens', 'assessment_starts', 'tour_form_views', 'tour_requests'))
    out = {}
    for k, r in rows.items():
        d = r['sent'] - r['bounced']
        out[k] = dict(sent=r['sent'], delivered=d, answered=r['answered'], per_100=round(100.0 * r['answered'] / d, 1) if d else None,
                      median_hours=round(statistics.median(r['hours']), 1) if r['hours'] else None, outcomes=dict(r['out']), we_answered=r['we_answered'],
                      tags_with_a_landing_on_record=len(r['landed']), landing_days_on_record=r['ldays'],
                      # the three below are what the last monitoring pass wrote (metrics.per_tag); never read them as a total
                      tags_in_current_window=r['tagged'], visits_in_current_window=r['visits'], steps_in_current_window=r['steps'])
    def journey(days=28):
        sb = cloud.get('scoreboard') or {}
        # One definition of '28 days' for every report: tagrecord.last_rows (the 28 Chicago days ending on today's
        # Chicago date, as the helper's outcomes_view counts them; ACQ-1837). With no rows in it, or an unreadable
        # cloud.json, every visit figure is None: unread, not 0.
        rows = tagrecord.last_rows(sb.get('daily') if isinstance(sb.get('daily'), list) else [], days)
        tot = collections.Counter()
        for r in rows:
            # 26 Dec 2026 (audit): a day that was not read is counted as unread, never added as 0.
            if r.get('genuine_visitors') is None: tot['unread_days_visits'] += 1
            tot['qualified_visits'] += int(r.get('genuine_visitors') or 0)
            tot['from_other_sites'] += int((r.get('by_source') or {}).get('referral') or 0)
            for k in ('assessment_starts', 'tour_form_views', 'tour_requests'):
                if r.get(k) is None: tot['unread_days_' + k] += 1
                tot[k] += int(r.get(k) or 0)
        got = lambda k, unread_key: (tot[k] if rows and tot[unread_key] < len(rows) else None)
        improved = sum(v['outcomes'].get('correction', 0) + v['outcomes'].get('addition', 0) for k, v in out.items() if 'VERIFY' in k)
        check_answers = sum(v['answered'] for k, v in out.items() if 'VERIFY' in k)
        domains = len({p.get('domain_sha256') for p in P})
        orgs = len(answered_email) + len(unmatched_threads)      # one first email went to one office: an answered email is an organisation that answered
        fu_n = sum(1 for e in E if e['_ap'].startswith('FOLLOW-UP'))
        return dict(emails=len(E), answers_from_people=len(P), organisations_that_answered=orgs, mail_domains_that_answered=domains, first_contacts=len(E) - fu_n, follow_ups=fu_n,
                    our_answers_to_people=sum(1 for o in OURS if o.get('type') == 'email_reply'), automatic_replies=len(AUTO), delivery_failures=len(bounced),
                    check_answers=check_answers,
                    check_answers_that_improved_a_page=improved, public_pages_that_list_us=(sb.get('outside_links') or {}).get('placements_live'),
                    completed_email_actions_without_a_send_time=NO_TIME,
                    days=days, window=[rows[0]['date_chicago'], rows[-1]['date_chicago']] if rows else None, days_with_a_row=len(rows),
                    qualified_visits=got('qualified_visits', 'unread_days_visits'), visits_from_other_sites=got('from_other_sites', 'unread_days_visits'),
                    assessment_starts=got('assessment_starts', 'unread_days_assessment_starts'), tour_form_views=got('tour_form_views', 'unread_days_tour_form_views'),
                    inquiries=got('tour_requests', 'unread_days_tour_requests'),
                    days_not_read={'visits': tot['unread_days_visits'], 'assessment_starts': tot['unread_days_assessment_starts'],
                                   'tour_form_views': tot['unread_days_tour_form_views'], 'tour_requests': tot['unread_days_tour_requests']})
    if a.by_thread:
        by_thread(a, st, g, E, answered_email); return
    if a.by_organisation:
        by_organisation(a, st, g, per_tag, E, P, OURS, answered_email, tag_days); return
    if a.list:
        for e in E:
            if e['_ap'] == a.list: print(e['id'], e['utc'], e['_cls'], '| answered' if e['id'] in answered_email else '', '|', (e.get('kind') or '')[:110])
        return
    J = journey()
    # answers by variant (29 Dec 2026, ACQ-2023): only emails whose prepared item names a variant
    VR = collections.defaultdict(lambda: dict(sent=0, delivered=0, answered=0))
    for e in E:
        v = var.get(e.get('tag'))
        if not v: continue
        r = VR[v]; r['sent'] += 1
        if e.get('tag') not in bounced: r['delivered'] += 1
        if e['id'] in answered_email: r['answered'] += 1
    for r in VR.values(): r['per_100'] = round(100.0 * r['answered'] / r['delivered'], 1) if r['delivered'] else None
    prepared_by_variant = dict(collections.Counter(var.values()))
    G_var = collections.defaultdict(list); G_cls = collections.defaultdict(list)
    for e in E:
        if var.get(e.get('tag')): G_var[var[e['tag']]].append(e)
        G_cls[str(e.get('_cls') or '(class not on file)')].append(e)
    FR_var = family_reach(G_var, E, P, answered_email, cloud, tag_days); FR_cls = family_reach(G_cls, E, P, answered_email, cloud, tag_days)
    if a.json: print(json.dumps(dict(emails=len(E), replies_from_people=len(P), automatic=len(AUTO), replies_not_matched=unmatched, by_approach=out, by_variant=dict(VR), prepared_by_variant=prepared_by_variant, reach_by_variant=FR_var, reach_by_class=FR_cls, journey=J), indent=1, ensure_ascii=False)); return
    print('emails', len(E), '| replies from people', len(P), '| automatic', len(AUTO), '| replies not matched to an email', unmatched)
    print('%-34s %5s %5s %4s %7s %6s  %s' % ('approach', 'sent', 'deliv', 'ans', 'per100', 'med h', 'outcomes of the answers'))
    for k, r in sorted(out.items(), key=lambda z: -z[1]['sent']):
        print('%-34s %5d %5d %4d %7s %6s  %s | tags with a landing on record %d (%d days)' % (k[:34], r['sent'], r['delivered'], r['answered'], r['per_100'], r['median_hours'], ', '.join('%s %d' % kv for kv in sorted(r['outcomes'].items(), key=lambda z: -z[1])), r['tags_with_a_landing_on_record'], r['landing_days_on_record']))
    print()
    print('BY VARIANT (prepared items naming a form; sent = completed email actions on those tags): prepared %s' % (prepared_by_variant or 'none'))
    for k, r in sorted(VR.items()): print('  %-16s sent %d, delivered %d, answered %d, per 100 %s' % (k, r['sent'], r['delivered'], r['answered'], r['per_100']))
    if not VR: print('  none sent yet')
    def show(title, FR):
        print(title)
        print('  %-30s %5s %5s %8s %9s %8s %6s' % ('', 'sends', 'ans', 'landdays', 'reqpage', 'requests', 'shown'))
        for k, r in sorted(FR.items(), key=lambda z: -z[1]['sends']):
            u = lambda v: 'unread' if v is None else v
            print('  %-30s %5d %5d %8s %9s %8s %6s' % (k[:30], r['sends'], r['answered'], r['tagged_landing_days'], u(r['request_page_openings']), u(r['requests_for_help']), u(r['organisations_shown_distribution'])))
        if not FR: print('  none sent yet')
    unsent = sorted(set(prepared_by_variant) - set(FR_var))
    print()
    print('WHAT REACHED FAMILIES (ACQ-2029): landdays = days with a landing on the tags (any page; the page is not recorded per tag);')
    print('  reqpage = openings of /help/ on those tags; requests = requests for help (0 only when every day since the first send was read as 0);')
    print('  shown = organisations that SHOWED distribution (their page carries the link, read by us, or their own words that it was handed out or posted).')
    print('  The better form has more reqpage and more shown per 100 sent; answers (ans) are an early sign only; answers with no opening do not make a form better.')
    show('BY VARIANT', FR_var)
    if unsent: print('  prepared, none sent yet: %s (every count unread until a send)' % ', '.join(unsent))
    show('BY CLASS', FR_cls)
    print()
    print('THE JOURNEY: %(emails)d emails -> %(answers_from_people)d answers from people (%(organisations_that_answered)d organisations) -> %(check_answers_that_improved_a_page)d of %(check_answers)d check answers improved a page -> %(public_pages_that_list_us)s public pages list us' % J)
    U = {k: ('unread' if v is None else v) for k, v in J.items()}
    print('             last %(days)d days (%(days_with_a_row)s with a row, %(window)s): %(qualified_visits)s qualified visits, %(visits_from_other_sites)s from other sites, %(assessment_starts)s assessment starts, %(tour_form_views)s tour-form views, %(inquiries)s inquiries; days not read: %(days_not_read)s' % U)
    if NO_TIME: print('             not counted as emails: %d completed email actions with no send time on record (%s)' % (len(NO_TIME), ', '.join(str(x) for x in NO_TIME)))
    print('             (which channel a tour-form view came from is not recorded; Search Console\'s links report is incomplete and is not a count of links)')
    print('COUNTS, each a different thing: %(emails)d emails = %(first_contacts)d first contacts (one per organisation written to) + %(follow_ups)d follow-ups; our %(our_answers_to_people)d answers to people are not in that number' % J)
    print('             answers from people: %(answers_from_people)d messages from %(organisations_that_answered)d organisations (%(mail_domains_that_answered)d mail domains: one domain can hold several offices); %(automatic_replies)d automatic replies; %(delivery_failures)d delivery failures' % J)
    print('             a placement is a public page read that day; a visit is a page load in the totals; a conversion is a tour request received')
# 29 Dec 2026 (ACQ-2029, work order of the audit session): a form and an outreach class are judged by what reaches
# families, not by answers. Five counts per group: sends; tagged landings (days with a landing on the group's tags; the
# page a tag landed on is not recorded per tag, so this is a landing on any page of the site); openings of the request
# page (/help/) on those tags (help_views_by_arrival of the daily rows); requests for help; and organisations that have
# SHOWN distribution, which is one of two things only: a page of theirs that carries the link, read by us
# (ops/research/placement_watch.json, known_placement), or their own words that it was handed out or posted (the
# answer's record says so). An answer that shows neither is an answer and nothing more. A count that cannot be read is
# None (printed 'unread'), never 0.
SHOWN_WORDS = re.compile(r"handed (it |them )?out|hands? (it |them )?out|(has|have|had|will have) posted|posted (it|the|our|a link)|put (it|the \w+|our \w+) (on|in) (their|its|the) (website|page|newsletter|board|bulletin)|included (it|the \w+|our \w+) in (their|its|the) (newsletter|bulletin|page)|printed (it|copies)|distributed|shared it with (families|clients|patients|members|residents)|now (on|in) (their|its) (website|page|newsletter|bulletin)", re.I)
HELP_LIVE = '2026-12-29'

def family_reach(groups, E, P, answered_email, cloud, tag_days):
    sb = cloud.get('scoreboard') or {}
    daily = sb.get('daily') if isinstance(sb.get('daily'), list) else []
    help_rows = [r for r in daily if isinstance(r, dict) and (r.get('date_chicago') or '') >= HELP_LIVE]
    try: watch = json.load(open('ops/research/placement_watch.json', encoding='utf-8')).get('pages', [])
    except Exception: watch = None
    placed_dom = None if watch is None else {_dh(x.get('url')) for x in watch if x.get('known_placement') and x.get('url')}
    placed_tag = set() if watch is None else {x.get('tag') for x in watch if x.get('known_placement') and x.get('tag')}
    said = collections.defaultdict(set)
    for p in P:
        if SHOWN_WORDS.search(p.get('kind') or ''): said[p.get('domain_sha256')].add(p.get('id'))
    out = {}
    for name, es in groups.items():
        tags = {e.get('tag') for e in es} - {None}; doms = {e.get('domain_sha256') for e in es} - {None}
        first = min((e['utc'][:10] for e in es if e.get('utc')), default=None)
        landing_days = sum(len(tag_days.get(tg) or ()) for tg in tags)
        # request page: only days since it went live; a day after the first send with no by-arrival record is unread
        rows = [r for r in help_rows if first and r['date_chicago'] >= max(first, HELP_LIVE)]
        if not rows: views = requests = None
        else:
            views = 0
            for r in rows:
                ba = r.get('help_views_by_arrival')
                if not isinstance(ba, dict): views = None; break
                views += sum(int(ba.get(tg) or 0) for tg in tags)
            # requests are not recorded per tag: 0 only when every day since the first send was read and its total is 0
            requests = 0 if all(isinstance(r.get('help_requests'), int) and r['help_requests'] == 0 for r in rows) else None
        if placed_dom is None: shown = None
        else:
            shown_d = {d for d in doms if d in placed_dom or d in said} | {e.get('domain_sha256') for e in es if e.get('tag') in placed_tag}
            shown = len(shown_d - {None})
        answered = sum(1 for e in es if e['id'] in answered_email)
        out[name] = dict(sends=len(es), organisations=len(doms), answered=answered, tagged_landing_days=landing_days,
                         request_page_openings=views, requests_for_help=requests, organisations_shown_distribution=shown,
                         first_send=first)
    return out

def _dh(url):
    import hashlib, urllib.parse
    if not url: return None
    h = (urllib.parse.urlparse(url).hostname or '').lower()
    if h.startswith('www.'): h = h[4:]
    return hashlib.sha256(h.encode()).hexdigest()[:16]

def by_organisation(a, st, g, per_tag, E, P, OURS, answered_email, tag_days=None):
    """One row per organisation (domain hash) that answered and is not closed for good. Names come from ops/growth.json
    'org' (organisations only); what each keeps for families comes from ops/operator/answerers_keeps.json when a
    session has read the organisation's own page (else 'not read yet')."""
    closed = set((st.get('outreach') or {}).get('closed_for_good') or [])
    try: keeps = json.load(open('ops/operator/answerers_keeps.json', encoding='utf-8')).get('by_domain', {})
    except Exception: keeps = {}
    try: watch = json.load(open('ops/research/placement_watch.json', encoding='utf-8')).get('pages', [])
    except Exception: watch = []
    items = [x for x in g.get('ready', []) if isinstance(x, dict)]
    name = {}
    for x in items:
        if x.get('domain_sha256') and x.get('org'): name.setdefault(x['domain_sha256'], (x['org'], x.get('class')))
    rows = []
    doms = []
    for p in P:
        d = p.get('domain_sha256')
        if d and d not in doms: doms.append(d)
    for d in doms:
        if d in closed: continue
        mine = sorted([e for e in E if e.get('domain_sha256') == d], key=lambda z: z['utc'])
        theirs = sorted([p for p in P if p.get('domain_sha256') == d], key=lambda z: z['utc'])
        first = mine[0] if mine else None
        ans = [(eid, p) for eid, p in answered_email.items() if p.get('domain_sha256') == d]
        h = None
        if ans:
            eid, p = min(ans, key=lambda z: z[1]['utc'])
            e = next((z for z in E if z['id'] == eid), None)
            if e and e['_t'] and t(p['utc']): h = round((t(p['utc']) - e['_t']).total_seconds() / 3600.0, 1)
        last_theirs = theirs[-1]['utc'] if theirs else ''
        ours_after = [o for o in OURS if o.get('domain_sha256') == d and o.get('utc', '') >= last_theirs]
        tags = {e.get('tag') for e in mine} - {None}
        nxt = sorted([x for x in items if (x.get('domain_sha256') == d or x.get('follow_up_to') in tags) and x.get('status') in ('ready', 'hold')], key=lambda z: z.get('not_before_utc') or '')
        visits = sum(int((per_tag.get(tg) or {}).get('genuine_visitors') or (per_tag.get(tg) or {}).get('genuine_visits') or (per_tag.get(tg) or {}).get('visits') or 0) for tg in tags if isinstance(per_tag.get(tg), dict))
        days = sorted({x for tg in tags for x in (tag_days or {}).get(tg, ()) if x})
        weeks = {tuple(dt.date.fromisoformat(x).isocalendar()[:2]) for x in days}
        # 26 Dec 2026 (ACQ-1830/1833): the link an organisation passes on to a family carries its own tag (an item's
        # family_tag, fd-*), so its landings are a family's and are counted apart from the email's tags.
        ftags = {x.get('family_tag') for x in items if x.get('family_tag') and (x.get('domain_sha256') == d or x.get('follow_up_to') in tags)}
        fdays = sorted({x for tg in ftags for x in (tag_days or {}).get(tg, ()) if x})
        fweeks = {tuple(dt.date.fromisoformat(x).isocalendar()[:2]) for x in fdays}
        w = [x.get('id') for x in watch if (x.get('tag') and x.get('tag') in tags) or _dh(x.get('url')) == d or x.get('id') in (keeps.get(d) or {}).get('watch_ids', [])]
        nm, cl = name.get(d, ('(name not on file)', None))
        rows.append(dict(domain_sha256=d, org=nm, cls=cl, first_approach=first['_ap'] if first else None, first_day=first['utc'][:10] if first else None,
                         emails=len(mine), answers=len(theirs), hours_to_first_answer=h,
                         answer_did=outcome(theirs[0].get('kind')) if theirs else None, last_answer=last_theirs[:10],
                         we_wrote_after_last_answer=bool(ours_after),
                         keeps=(keeps.get(d) or {}).get('keeps', 'not read yet'), keeper_page=(keeps.get(d) or {}).get('page'),
                         next_step=(nxt[0].get('class') or nxt[0].get('type')) + ': ' + (nxt[0].get('frame') or nxt[0].get('subject') or '')[:80] if nxt else None,
                         next_day=(nxt[0].get('not_before_utc') or '')[:10] if nxt else None, next_status=nxt[0].get('status') if nxt else None,
                         watched=w, visits_on_tags=visits, landing_days=days, weeks_with_a_landing=len(weeks),
                         family_tags=sorted(ftags), family_landing_days=fdays, family_weeks_with_a_landing=len(fweeks)))
    if a.json: print(json.dumps(rows, indent=1, ensure_ascii=False)); return
    print('organisations that answered and are not closed:', len(rows))
    landed = [r for r in rows if r['landing_days']]
    print('landings on their tags, from the daily rows (visits_on_tags is the current window only): %d organisations with one or more days, %d with days in two or more weeks. A tag on an email link cannot tell the office from a family.'
          % (len(landed), sum(1 for r in landed if r['weeks_with_a_landing'] >= 2)))
    for r in sorted(landed, key=lambda z: (-z['weeks_with_a_landing'], z['org'] or '')):
        print('  %s | keeps: %s | days: %s' % (r['org'], r['keeps'], ', '.join(r['landing_days'])))
    fam = [r for r in rows if r['family_tags']]
    fl = [r for r in fam if r['family_landing_days']]
    print('family links (fd-*, the link an organisation passes on): %d organisations hold one; %d with landings, %d in two or more weeks.'
          % (len(fam), len(fl), sum(1 for r in fl if r['family_weeks_with_a_landing'] >= 2)))
    for r in sorted(fl, key=lambda z: (-z['family_weeks_with_a_landing'], z['org'] or '')):
        print('  %s | family days: %s' % (r['org'], ', '.join(r['family_landing_days'])))
    for r in rows:
        print('%(domain_sha256)s | %(org)s | %(cls)s | first %(first_approach)s %(first_day)s | answers %(answers)d, %(hours_to_first_answer)s h, %(answer_did)s | we wrote after: %(we_wrote_after_last_answer)s | keeps: %(keeps)s | next: %(next_step)s %(next_day)s | watched %(watched)s | visits %(visits_on_tags)d' % r)


def by_thread(a, st, g, E, answered_email):
    """24 Dec 2026 (ESCG worker ACQ-1627 part 2): one row per answered thread, keyed by the tag of the email that was
    answered, so that several offices behind one mail domain (State agencies) each stand under their own name. Beside
    each row: how many answered threads share its mail domain. Names come from ops/growth.json 'org' by tag
    (organisations only)."""
    closed = set((st.get('outreach') or {}).get('closed_for_good') or [])
    org = {}
    for x in g.get('ready', []):
        if isinstance(x, dict) and x.get('tag') and x.get('org'): org.setdefault(x['tag'], (x['org'], x.get('class')))
    byid = {e['id']: e for e in E}
    dom_n = collections.Counter(p.get('domain_sha256') for p in answered_email.values())
    rows = []
    for eid, p in answered_email.items():
        e = byid.get(eid)
        if not e or p.get('domain_sha256') in closed: continue
        nm, cl = org.get(e.get('tag'), ('(name not on file)', None))
        h = round((t(p['utc']) - e['_t']).total_seconds() / 3600.0, 1) if e['_t'] and t(p['utc']) else None
        rows.append(dict(tag=e.get('tag'), org=nm, cls=cl, approach=e['_ap'], first_day=e['utc'][:10], hours_to_answer=h,
                         answer_did=outcome(p.get('kind')), domain_sha256=p.get('domain_sha256'),
                         answered_threads_on_domain=dom_n.get(p.get('domain_sha256'), 0)))
    rows.sort(key=lambda r: r['first_day'])
    if a.json: print(json.dumps(rows, indent=1, ensure_ascii=False)); return
    print('answered threads (not closed for good):', len(rows), '| mail domains:', len({r['domain_sha256'] for r in rows}))
    for r in rows:
        print('%(tag)s | %(org)s | %(cls)s | %(approach)s %(first_day)s | %(hours_to_answer)s h | %(answer_did)s | threads on this domain: %(answered_threads_on_domain)d' % r)

if __name__ == '__main__': main()
