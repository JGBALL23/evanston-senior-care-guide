#!/usr/bin/env python3
"""Post spacing check (ESCG worker cse_014eaiSbVxuAqdTD22pRU6k5, 25 Dec 2026, lab lens operations).

Why: on 25 Dec seven ready post rows (Lake Forest, Wilmette, Rogers Park and their follow-on rows) sat minutes
inside the rule 'each group at least 7 days apart' (ops/state.json posting_cap), and no check caught it.
What: for every ready post_text in ops/growth.json, in time order per group, the earliest allowed time is
7 days after the group's latest submitted post in ops/state.json posts (declined posts do not count) or after
the previous ready post in the same group. Prints JSON with each post and its verdict; exit 1 when any is early.
Reads only; writes nothing. Use: python3 -I ops/tools/post_gap_check.py [STATE_DIR]   (default: the repo root)
"""
import json, os, re, sys
from datetime import datetime, timedelta

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
st = json.load(open(os.path.join(root, 'ops/state.json')))
gr = json.load(open(os.path.join(root, 'ops/growth.json')))
GAP = timedelta(days=7)
def t(s): return datetime.strptime(s[:16], '%Y-%m-%dT%H:%M')
def fmt(d): return d.strftime('%Y-%m-%dT%H:%MZ')
NAMES = {}
def key(v):
    v = v or ''
    k = v.split(' ')[0].strip()
    if k.startswith('group:'):
        return k
    for name, gk in NAMES.items():
        if name and name in v.lower():
            return gk
    return k

last = {}
for p in st.get('posts', []):
    s = p.get('submitted_utc') or ''
    if p.get('status') == 'declined' or not re.match(r'\d{4}-\d\d-\d\dT\d\d:\d\d', s):
        continue
    k = key(p.get('venue'))
    if p.get('venue_name'):
        NAMES[p['venue_name'].lower()] = k
    last[k] = max(last.get(k, t(s)), t(s))

posts = [x for x in gr.get('ready', []) if x.get('type') == 'post_text' and x.get('status') == 'ready'
         and x.get('not_before_utc')]
posts.sort(key=lambda x: x['not_before_utc'])
out, early = [], 0
for x in posts:
    k = key(x.get('venue'))
    nb = t(x['not_before_utc'])
    prev = last.get(k)
    ok_from = prev + GAP if prev else None
    verdict = 'ok' if (ok_from is None or nb >= ok_from) else 'early'
    if k.startswith('group:') or k in last or prev:
        last[k] = max(nb, ok_from) if ok_from else nb
    if verdict == 'early':
        early += 1
    out.append({'post': x.get('action_id') or x.get('tag'), 'group': k, 'not_before_utc': x['not_before_utc'],
                'previous': fmt(prev) if prev else None, 'earliest': fmt(ok_from) if ok_from else None, 'verdict': verdict})
print(json.dumps({'checked': len(out), 'early': early, 'posts': out}, indent=1))
sys.exit(1 if early else 0)
