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
What the lesson is and how it is applied: ops/strategy/lessons/2026-12-24-verification-led-acquisition.md
"""
import json, re, sys, collections, datetime as dt, statistics, argparse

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
    ap = argparse.ArgumentParser(); ap.add_argument('--json', action='store_true'); ap.add_argument('--since'); ap.add_argument('--list')
    ap.add_argument('--state', default='ops/state.json'); ap.add_argument('--growth', default='ops/growth.json'); ap.add_argument('--cloud', default='ops/cloud.json')
    a = ap.parse_args()
    st = json.load(open(a.state, encoding='utf-8')); g = json.load(open(a.growth, encoding='utf-8'))
    try: cloud = json.load(open(a.cloud, encoding='utf-8'))
    except Exception: cloud = {}
    per_tag = (cloud.get('metrics') or {}).get('per_tag') or {}
    cls = {}
    for x in g.get('ready', []):
        if isinstance(x, dict) and x.get('tag'): cls[x['tag']] = x.get('class')
    A = st['actions']
    E = [x for x in A if x.get('type') == 'email' and x.get('status') == 'completed' and x.get('utc') and (not a.since or x['utc'] >= a.since)]
    for e in E: e['_ap'] = approach(e.get('kind')); e['_t'] = t(e['utc']); e['_cls'] = cls.get(e.get('tag'))
    bounced = {x.get('tag') for x in A if x.get('type') == 'bounce'}
    P = [x for x in A if x.get('type') == 'reply' and x.get('utc') and (not a.since or x['utc'] >= a.since)]
    AUTO = [x for x in A if x.get('type') == 'auto_reply']
    OURS = [x for x in A if x.get('type') == 'email_reply' or (x.get('type') == 'email' and x['id'].startswith('A-'))]
    by_tag = collections.defaultdict(list); by_dom = collections.defaultdict(list)
    for e in E:
        by_tag[e.get('tag')].append(e); by_dom[e.get('domain_sha256')].append(e)
    rows = collections.defaultdict(lambda: dict(sent=0, bounced=0, answered=0, hours=[], out=collections.Counter(), we_answered=0, tags=set(), visits=0, steps=0, tagged=0))
    answered_email = {}
    unmatched = 0
    for p in P:
        pt = t(p['utc']); cand = [e for e in by_tag.get(p.get('tag'), []) if e['_t'] and pt and e['_t'] <= pt]
        if not cand: cand = [e for e in by_dom.get(p.get('domain_sha256'), []) if e['_t'] and pt and e['_t'] <= pt]
        if not cand: unmatched += 1; continue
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
                      tags_with_visits_on_file=r['tagged'], tagged_visits=r['visits'], tour_path_steps=r['steps'])
    def journey(days=28):
        sb = cloud.get('scoreboard') or {}; rows = sb.get('daily') or []
        cut = (dt.date.today() - dt.timedelta(days=days - 1)).isoformat()
        tot = collections.Counter()
        for r in rows if isinstance(rows, list) else []:
            if str(r.get('date_chicago', '')) < cut: continue
            tot['qualified_visits'] += int(r.get('genuine_visitors') or 0)
            tot['from_other_sites'] += int((r.get('by_source') or {}).get('referral') or 0)
            for k in ('assessment_starts', 'tour_form_views', 'tour_requests'): tot[k] += int(r.get(k) or 0)
        improved = sum(v['outcomes'].get('correction', 0) + v['outcomes'].get('addition', 0) for k, v in out.items() if 'VERIFY' in k)
        check_answers = sum(v['answered'] for k, v in out.items() if 'VERIFY' in k)
        orgs = len({p.get('domain_sha256') for p in P})
        return dict(emails=len(E), answers_from_people=len(P), organisations_that_answered=orgs, check_answers=check_answers,
                    check_answers_that_improved_a_page=improved, public_pages_that_list_us=(sb.get('outside_links') or {}).get('placements_live'),
                    days=days, qualified_visits=tot['qualified_visits'], visits_from_other_sites=tot['from_other_sites'],
                    assessment_starts=tot['assessment_starts'], tour_form_views=tot['tour_form_views'], inquiries=tot['tour_requests'])
    if a.list:
        for e in E:
            if e['_ap'] == a.list: print(e['id'], e['utc'], e['_cls'], '| answered' if e['id'] in answered_email else '', '|', (e.get('kind') or '')[:110])
        return
    J = journey()
    if a.json: print(json.dumps(dict(emails=len(E), replies_from_people=len(P), automatic=len(AUTO), replies_not_matched=unmatched, by_approach=out, journey=J), indent=1, ensure_ascii=False)); return
    print('emails', len(E), '| replies from people', len(P), '| automatic', len(AUTO), '| replies not matched to an email', unmatched)
    print('%-34s %5s %5s %4s %7s %6s  %s' % ('approach', 'sent', 'deliv', 'ans', 'per100', 'med h', 'outcomes of the answers'))
    for k, r in sorted(out.items(), key=lambda z: -z[1]['sent']):
        print('%-34s %5d %5d %4d %7s %6s  %s | visits on tags %d (steps %d)' % (k[:34], r['sent'], r['delivered'], r['answered'], r['per_100'], r['median_hours'], ', '.join('%s %d' % kv for kv in sorted(r['outcomes'].items(), key=lambda z: -z[1])), r['tagged_visits'], r['tour_path_steps']))
    print()
    print('THE JOURNEY: %(emails)d emails -> %(answers_from_people)d answers from people (%(organisations_that_answered)d organisations) -> %(check_answers_that_improved_a_page)d of %(check_answers)d check answers improved a page -> %(public_pages_that_list_us)s public pages list us' % J)
    print('             last %(days)d days: %(qualified_visits)d qualified visits, %(visits_from_other_sites)d from other sites, %(assessment_starts)d assessment starts, %(tour_form_views)d tour-form views, %(inquiries)d inquiries' % J)
    print('             (links Google counts: read in Search Console; which channel a tour-form view came from is not recorded)')
if __name__ == '__main__': main()
