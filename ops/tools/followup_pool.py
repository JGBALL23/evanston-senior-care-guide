#!/usr/bin/env python3
"""Who may still get THE ONE FOLLOW-UP (owner, 22 Dec 2026), counted from what was SENT.

Usage (from the loop clone):
  python3 ops/tools/followup_pool.py [--min-days 5] [--max-days 45] [--pages DIR] [--json]

Why (worker lab look, lens operations, 23 Dec 2026): picking candidates from ops/growth.json
items alone misses follow-ups that went out without a growth.json item naming follow_up_to.
Example: em-1210r28 looked unanswered and unfollowed in growth.json, but ops/state.json shows
a second email (em-1214n02) to the same domain on 14 Dec. This tool counts emails per domain
in ops/state.json actions, which is the record of what was really sent.

An organisation is in the pool when, by domain hash in ops/state.json actions:
  - exactly one completed outgoing email (type email or form), sent between --max-days and
    --min-days ago;
  - no reply, auto_reply, email_reply or bounce;
  - the domain is not in outreach.closed_for_good;
  - no item in ops/growth.json (ready, hold or shipped) has follow_up_to naming that email's tag.
A shared mailbox domain (gmail.com, a large system) groups unrelated organisations under one
hash; those rows are flagged shared=True and need the address check of stock_check.py.

With --pages DIR (a folder of saved live pages, *.html), each candidate also shows which pages
name the organisation (the first part of its growth.json org name, case ignored). A live line
that names the organisation is the follow-up the stock guidance ranks first (verify-our-line).
Prints tags, dates, classes and organisation names only: never an address or a person.
"""
import datetime, glob, html, json, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def arg(name, default):
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


def main():
    min_days = int(arg('--min-days', 5))
    max_days = int(arg('--max-days', 45))
    pages = arg('--pages', None)
    state = json.load(open(os.path.join(ROOT, 'state.json'), encoding='utf-8'))
    growth = json.load(open(os.path.join(ROOT, 'growth.json'), encoding='utf-8'))
    now = datetime.datetime.now(datetime.timezone.utc)
    sent = defaultdict(list)
    answered = set()
    for a in state.get('actions', []):
        d = a.get('domain_sha256')
        if not d:
            continue
        t = a.get('type')
        if t in ('email', 'form') and a.get('status') == 'completed':
            sent[d].append(a)
        elif t in ('reply', 'auto_reply', 'email_reply', 'bounce'):
            answered.add(d)
    closed = set(map(str, state.get('outreach', {}).get('closed_for_good') or []))
    followed = {x.get('follow_up_to') for x in growth.get('ready', []) if x.get('follow_up_to')}
    by_tag = {x.get('tag'): x for x in growth.get('ready', []) if x.get('tag')}
    shared = defaultdict(set)
    for x in growth.get('ready', []):
        if x.get('domain_sha256') and x.get('org'):
            shared[x['domain_sha256']].add(x['org'])
    texts = {}
    if pages:
        for f in glob.glob(os.path.join(pages, '*.html')):
            h = open(f, encoding='utf-8', errors='ignore').read()
            h = re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S)
            texts[os.path.basename(f)] = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).lower()
    rows = []
    for d, acts in sent.items():
        if len(acts) != 1 or d in answered or d in closed:
            continue
        a = acts[0]
        try:
            when = datetime.datetime.strptime(a['utc'][:16], '%Y-%m-%dT%H:%M').replace(tzinfo=datetime.timezone.utc)
        except (KeyError, ValueError):
            continue
        age = (now - when).days
        if not (min_days <= age <= max_days):
            continue
        tag = a.get('tag')
        if tag in followed:
            continue
        item = by_tag.get(tag, {})
        org = item.get('org') or ''
        row = {'tag': tag, 'sent': a['utc'][:10], 'days': age, 'class': item.get('class'),
               'org': org[:80], 'shared': len(shared.get(d, ())) > 1}
        if texts and org:
            key = re.split(r'[,(]| - | — ', org)[0].strip().lower()
            row['named_on'] = sorted(n for n, t in texts.items() if len(key) >= 6 and key in t)
        rows.append(row)
    rows.sort(key=lambda r: (not r.get('named_on'), r['sent']))
    if '--json' in sys.argv:
        print(json.dumps(rows, indent=1, ensure_ascii=False))
    else:
        print(f'{len(rows)} organisations with one email, unanswered, {min_days}-{max_days} days old, no follow-up')
        for r in rows:
            extra = (' named on ' + ', '.join(r['named_on'])) if r.get('named_on') else ''
            print(f"{r['sent']} {str(r['tag']):<14} {str(r['class'])[:28]:<28} {r['org'][:60]}{' [shared domain]' if r['shared'] else ''}{extra}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
