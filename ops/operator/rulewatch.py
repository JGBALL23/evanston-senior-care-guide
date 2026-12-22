#!/usr/bin/env python3
"""rulewatch: no restriction comes back unseen.

The owner, 22 Dec 2026: "Verify that future sessions cannot silently reintroduce removed restrictions under a
different name." "Never interpret my historical agreement with a general strategy as permanent authorization for a
specific numerical limitation you later introduced."

Run from the root of a checkout of ops/operator-state. Read only, unless --accept is given.

  python3 ops/operator/rulewatch.py                  what changed in the rule texts since the baseline; words put in
                                                     the owner's mouth that his recorded words do not hold; places
                                                     where a record calls a limit "the owner's"
  ESCG_SUPERVISOR=1 python3 ops/operator/rulewatch.py --accept "who, why"
                                                     after the changes were read: write the new baseline

What it reads as RULE TEXTS: ops/GOVERNANCE.md, ops/GROWTH-LOOP.md, the annexes, the operator's procedures, the
helper's constants, the standing rules (controller/addenda), the planner's working texts and settings, the plan's
time split, principles and cadences, and the operator's posting and sending rules. A sentence that is new in any of
them is printed, whatever its wording: a restriction cannot be renamed past this, because every new sentence shows.
It judges nothing. Whoever runs it reads the list. A new restriction that the owner did not give is removed, or it
goes to him as a RULE PROPOSAL; only then is the baseline accepted. It adds no wait, cap or approval of its own.
"""
import glob, hashlib, json, os, re, sys

BASE = 'ops/operator/rule-baseline.json'
FILES = ['ops/GOVERNANCE.md', 'ops/GROWTH-LOOP.md', 'ops/operator/send-pass.txt', 'ops/operator/form-pass.txt',
         'ops/operator/facebook-operator.md', 'ops/operator/sender-transition.md', 'ops/operator/disclosure-policy.md']
SHAPE = re.compile(r"(?i)\b(at most|up to|no more than|at least|maximum|minimum|ceiling|cap(?:s|ped)?|limit(?:s|ed)?|"
                   r"quota|slot|cooldown|cool-down|rest(?:s|ed|ing)?|wait(?:s|ing)? (?:for|until)|not before|only (?:on|"
                   r"once|after|between)|once a (?:day|week)|per (?:day|week|session)|a (?:day|week|weekday)\b|every \d+)")
CLAIM = re.compile(r"(?i)\b(?:owner'?s|his|joseph'?s)\s+(?:own\s+|daily\s+|weekly\s+)?(?:new[- ]guide\s+|page\s+|posting\s+|"
                   r"post\s+|sending\s+|email\s+|guide\s+)?(?:limit|limits|cap|caps|ceiling|ceilings|quota|quotas|slots?)\b")


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def sentences(text):
    out = []
    for part in re.split(r'(?<=[.;:!?])\s+(?=[A-Z(\[\'"0-9`*-])', norm(text)):
        part = part.strip()
        if len(part) >= 12:
            out.append(part)
    return out


def h(s):
    return hashlib.sha256(norm(s).encode('utf-8')).hexdigest()[:12]


def corpus():
    c = {}
    for f in FILES + sorted(glob.glob('ops/procedure/*.md')):
        if os.path.exists(f):
            c[f] = open(f, encoding='utf-8').read()
    if os.path.exists('ops/loopctl.py'):
        lines = [l.rstrip() for l in open('ops/loopctl.py', encoding='utf-8') if re.match(r'^[A-Z][A-Z0-9_, ]* = ', l)]
        c['ops/loopctl.py constants'] = '. '.join(lines) + '.'
    e = json.load(open('ops/esc-tour-loop.json', encoding='utf-8'))
    for a in (e.get('controller') or {}).get('addenda') or []:
        if isinstance(a, dict) and a.get('rule') and not a.get('retired'):
            c['standing rule %s' % a.get('utc')] = a['rule']
    pc_ = (e.get('controller') or {}).get('procedure_core')
    if pc_:
        c['controller/procedure_core (the pins of the worker\'s core in Airtable)'] = json.dumps(pc_, ensure_ascii=False, sort_keys=True)
    pl = e.get('planner') or {}
    for k in ('project_discovery', 'stock', 'frontier', 'package', 'operating_window', 'improve'):
        v = pl.get(k) if isinstance(pl.get(k), dict) else {}
        for f in ('how', 'about', 'why'):
            if isinstance(v.get(f), str):
                c['planner/%s/%s' % (k, f)] = v[f]
        nums = ['%s = %s' % (f, json.dumps(x)) for f, x in sorted(v.items())
                if isinstance(x, (int, float, bool, list)) and not isinstance(x, dict) and f not in ('log', 'classes', 'questions', 'lenses')
                and (not isinstance(x, list) or all(isinstance(i, (str, int, float)) for i in x) and len(x) <= 6)]
        if nums:
            c['planner/%s settings' % k] = '. '.join(nums) + '.'
    for f in ('gate', 'how_to_use', 'budget_note'):
        if isinstance(pl.get(f), str):
            c['planner/%s' % f] = pl[f]
    c['planner settings'] = '. '.join('%s = %s' % (k, json.dumps(v)) for k, v in sorted(pl.items())
                                      if isinstance(v, (int, float, bool))) + '.'
    c['planner lanes'] = '. '.join('%s owner_wip_limit = %s' % (l.get('id'), l.get('owner_wip_limit'))
                                   for l in pl.get('lanes') or [] if isinstance(l, dict)) + '.'
    c['planner angles'] = '. '.join('%s recheck_hours = %s; output: %s' % (a.get('id'), a.get('recheck_hours'), a.get('output'))
                                    for a in pl.get('angles') or [] if isinstance(a, dict)) + '.'
    s = e.get('strategy') or {}
    for f in ('time_split', 'how_to_use'):
        if isinstance(s.get(f), str):
            c['strategy/%s' % f] = s[f]
    if s.get('principles'):
        c['strategy/principles'] = json.dumps(s['principles'], ensure_ascii=False)
    c['strategy/programs cadence'] = '. '.join('%s: %s' % (p.get('id'), p.get('cadence')) for p in s.get('programs') or []
                                              if isinstance(p, dict)) + '.'
    st = json.load(open('ops/state.json', encoding='utf-8'))
    pc = st.get('posting_cap') if isinstance(st.get('posting_cap'), dict) else {}
    c['operator posting_cap'] = str(pc.get('rule') or '')
    c['operator posting_rules'] = json.dumps(st.get('posting_rules') or [], ensure_ascii=False)
    o = st.get('outreach') or {}
    c['operator outreach rule'] = str(o.get('rule') or '') + ' ' + str(o.get('stop_rule') or '')
    return c, e


def owner_words(e):
    parts = []
    for d in e.get('owner_decisions') or []:
        for k in ('said', 'words', 'decision'):
            v = d.get(k)
            parts.append(' '.join(v) if isinstance(v, list) else str(v or ''))
    if os.path.exists('ops/procedure/owner-words.md'):
        parts.append(open('ops/procedure/owner-words.md', encoding='utf-8').read())
    return norm(' '.join(parts)).replace('\u2019', "'")


def quotes(text):
    return [q for q in re.findall(r'"([^"\n]{25,600})"', text)]


def claims(e):
    found = []

    def scan(where, obj):
        t = json.dumps(obj, ensure_ascii=False) if not isinstance(obj, str) else obj
        for m in CLAIM.finditer(t):
            found.append('%s: ...%s...' % (where, norm(t[max(0, m.start() - 90):m.end() + 110])))
    sess = sorted((s for s in (e.get('controller') or {}).get('sessions') or [] if isinstance(s, dict)),
                  key=lambda s: str(s.get('end_utc') or ''))[-40:]
    for s in sess:
        scan('session %s' % s.get('end_utc'), {k: s.get(k) for k in ('outcome', 'stop', 'considered', 'resume_when')})
    for q in e.get('queue') or []:
        scan('task %s' % q.get('id'), {k: v for k, v in q.items() if k in ('task', 'waiting_for', 'done_when') or k.startswith('note')})
    scan('planner/next_discovery', (e.get('planner') or {}).get('next_discovery') or '')
    if os.path.exists('ops/strategy/LEDGER.json'):
        for en in json.load(open('ops/strategy/LEDGER.json', encoding='utf-8')).get('entries') or []:
            v = en.get('volume') if isinstance(en.get('volume'), dict) else {}
            scan('ledger %s' % en.get('id'), {k: v.get(k) for k in ('ceiling', 'ten_times', 'next_step', 'blocked_by')})
            ce = v.get('ceiling') if isinstance(v.get('ceiling'), dict) else {}
            if ce.get('held_by') == 'owner':
                found.append('ledger %s: ceiling held_by owner: %s' % (en.get('id'), norm(str(ce.get('what')))[:160]))
    return found


def main():
    c, e = corpus()
    now = {k: sorted(set(h(s) for s in sentences(t))) for k, t in c.items()}
    gov = c.get('ops/GOVERNANCE.md', '')
    ow = owner_words(e)
    qnow = {h(q): q for q in quotes(gov) if norm(q).replace('\u2019', "'").rstrip('.,;') not in ow}
    if '--accept' in sys.argv:
        if os.environ.get('ESCG_SUPERVISOR') != '1':
            sys.exit('the baseline is accepted by the supervising session only (ESCG_SUPERVISOR=1), after the changes were read')
        why = sys.argv[sys.argv.index('--accept') + 1] if len(sys.argv) > sys.argv.index('--accept') + 1 else ''
        if not why.strip():
            sys.exit('say who accepts and why')
        utc = os.popen('date -u +%Y-%m-%dT%H:%MZ').read().strip()
        json.dump({'about': 'baseline of ops/operator/rulewatch.py: hashes of the sentences in the rule texts and of the '
                            'quotations in ops/GOVERNANCE.md that are not the owner\'s recorded words, as last read',
                   'accepted_utc': utc, 'accepted': why, 'sentences': now, 'quotations_not_found_in_his_recorded_words': sorted(qnow)},
                  open(BASE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(json.dumps({'accepted_utc': utc, 'texts': len(now), 'sentences': sum(len(v) for v in now.values())}))
        return
    base = json.load(open(BASE, encoding='utf-8')) if os.path.exists(BASE) else {'sentences': {}, 'quotations_not_found_in_his_recorded_words': []}
    added, gone = [], 0
    for k, t in c.items():
        old = set(base['sentences'].get(k) or [])
        for s in sentences(t):
            if h(s) not in old:
                added.append((bool(SHAPE.search(s)), k, s))
        gone += len(old - set(now[k]))
    lost = [k for k in base['sentences'] if k not in c]
    added.sort(key=lambda x: (not x[0], x[1]))
    newq = [q for k, q in qnow.items() if k not in set(base.get('quotations_not_found_in_his_recorded_words') or [])]
    out = {'baseline': base.get('accepted_utc'), 'baseline_note': base.get('accepted'),
           'new_or_changed_sentences': len(added), 'of_them_shaped_like_a_restriction': sum(1 for a in added if a[0]),
           'sentences_removed': gone, 'rule_texts_gone': lost,
           'new_quotations_in_GOVERNANCE_not_in_his_recorded_words': {'count': len(newq), 'first': newq[:25]},
           'records_that_call_a_limit_the_owners': (lambda c_: {'count': len(c_), 'newest': c_[-25:]})(claims(e)),
           'sentences': [{'restriction_shaped': a[0], 'where': a[1], 'text': a[2][:420]} for a in added[:60]],
           'read_me': 'A new restriction the owner did not give is removed or goes to him as a RULE PROPOSAL. A limit is his '
                      'only where his own recorded sentence carries it (ops/GOVERNANCE.md, 22 December 2026). A changed rule '
                      'text is named in his next daily update, with who changed it and why.'}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    sys.exit(3 if (added or newq or lost) else 0)


if __name__ == '__main__':
    main()
