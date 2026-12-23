#!/usr/bin/env python3
"""rulewatch: no restriction comes back unseen.

The owner, 22 Dec 2026: "Verify that future sessions cannot silently reintroduce removed restrictions under a
different name." "Never interpret my historical agreement with a general strategy as permanent authorization for a
specific numerical limitation you later introduced." And the same day, 15:34 Chicago: "Yes, automate the independent
restriction check in the Daily Report. Report discrepancies without requiring routine approval from me."

Run from the root of a checkout of ops/operator-state. Read only, unless --accept is given.

  python3 ops/operator/rulewatch.py                  what changed in the rule texts since the baseline; words put in
                                                     the owner's mouth that his recorded words do not hold; places
                                                     where a record calls a limit "the owner's"
  python3 ops/operator/rulewatch.py --against REV    the same reading against the branch as it stood at a revision
  python3 ops/operator/rulewatch.py --since-hours 26 ... or as it stood that many hours ago (the newest commit that
                                                     is older; in a shallow clone the oldest commit it holds). This
                                                     reading does not use the baseline: the Daily Report runs it, so
                                                     the check does not rest on what the supervising session accepted.
  ESCG_SUPERVISOR=1 python3 ops/operator/rulewatch.py --accept "who, why"
                                                     after the changes were read: write the new baseline

What it reads as RULE TEXTS: ops/GOVERNANCE.md, ops/GROWTH-LOOP.md, the annexes, the operator's procedures, the
constants of the helper and of the volume script, the standing rules (controller/addenda), the pins of the worker's
core, the planner's working texts and settings, the plan's principles and cadences (and a time split, should one
return), and the operator's posting and sending rules. A sentence that is new in any of them is printed, whatever
its wording: a restriction cannot be renamed past this, because every new sentence shows. It judges nothing. Whoever
runs it reads the list. A new restriction that the owner did not give is removed, or it goes to him as a RULE
PROPOSAL; only then is the baseline accepted. It adds no wait, cap or approval of its own.

WHOSE WORDS: a quotation on the governance page counts as the owner's when owner_decisions or the annex owner-words
holds it, or when ops/operator/owner-words-verified.json lists it as read in a message he typed himself. A
quotation that only his audit gives as his, from a message this session's tools cannot open, is listed in that
file as such and counted apart: it is labelled, not hidden.
"""
import glob, hashlib, json, os, re, subprocess, sys

BASE = 'ops/operator/rule-baseline.json'
VERIFIED = 'ops/operator/owner-words-verified.json'
FILES = ['ops/GOVERNANCE.md', 'ops/GROWTH-LOOP.md', 'ops/operator/send-pass.txt', 'ops/operator/form-pass.txt',
         'ops/operator/facebook-operator.md', 'ops/operator/sender-transition.md', 'ops/operator/disclosure-policy.md']
CODE = ['ops/loopctl.py', 'ops/operator/volume_evidence.py']
SHAPE = re.compile(r"(?i)\b(at most|up to|no more than|at least|maximum|minimum|ceiling|cap(?:s|ped)?|limit(?:s|ed)?|"
                   r"quota|slot|cooldown|cool-down|rest(?:s|ed|ing)?|wait(?:s|ing)? (?:for|until)|not before|only (?:on|"
                   r"once|after|between)|once a (?:day|week)|per (?:day|week|session)|a (?:day|week|weekday)\b|every \d+)")
CLAIM = re.compile(r"(?i)\b(?:owner'?s|his|joseph'?s)\s+(?:own\s+|daily\s+|weekly\s+)?(?:new[- ]guide\s+|page\s+|posting\s+|"
                   r"post\s+|sending\s+|email\s+|guide\s+)?(?:limit|limits|cap|caps|ceiling|ceilings|quota|quotas|slots?)\b")


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def plain(s):
    return norm(s).replace('\u2019', "'").rstrip('.,;')


def sentences(text):
    out = []
    for part in re.split(r'(?<=[.;:!?])\s+(?=[A-Z(\[\'"0-9`*-])', norm(text)):
        part = part.strip()
        if len(part) >= 12:
            out.append(part)
    return out


def h(s):
    return hashlib.sha256(norm(s).encode('utf-8')).hexdigest()[:12]


def git(*a):
    r = subprocess.run(('git',) + a, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


class Tree:
    """The files of the working tree, or of a revision (rev)."""

    def __init__(self, rev=None):
        self.rev = rev

    def read(self, path):
        if self.rev is None:
            return open(path, encoding='utf-8').read() if os.path.exists(path) else None
        return git('show', '%s:%s' % (self.rev, path))

    def annexes(self):
        if self.rev is None:
            return sorted(glob.glob('ops/procedure/*.md'))
        ls = git('ls-tree', '--name-only', self.rev, 'ops/procedure/') or ''
        return sorted(p for p in ls.split('\n') if p.endswith('.md'))

    def json(self, path, default):
        t = self.read(path)
        try:
            return json.loads(t) if t else default
        except Exception:
            return default


def corpus(tree):
    c = {}
    for f in FILES + tree.annexes():
        t = tree.read(f)
        if t is not None:
            c[f] = t
    for f in CODE:
        t = tree.read(f)
        if t is not None:
            lines = [l.rstrip() for l in t.split('\n') if re.match(r'^[A-Z][A-Z0-9_, ]* = ', l)]
            c['%s constants' % f] = '. '.join(lines) + '.'
    e = tree.json('ops/esc-tour-loop.json', {})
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
    st = tree.json('ops/state.json', {})
    pc = st.get('posting_cap') if isinstance(st.get('posting_cap'), dict) else {}
    c['operator posting_cap'] = str(pc.get('rule') or '')
    c['operator posting_rules'] = json.dumps(st.get('posting_rules') or [], ensure_ascii=False)
    o = st.get('outreach') or {}
    c['operator outreach rule'] = str(o.get('rule') or '') + ' ' + str(o.get('stop_rule') or '')
    return c, e


def owner_words(tree, e):
    """His words as the records hold them, and the quotations only his audit gives as his."""
    parts = []
    for d in e.get('owner_decisions') or []:
        for k in ('said', 'words', 'decision'):
            v = d.get(k)
            parts.append(' '.join(v) if isinstance(v, list) else str(v or ''))
    parts.append(tree.read('ops/procedure/owner-words.md') or '')
    v = tree.json(VERIFIED, {})
    for x in v.get('read_in_a_message_he_typed') or []:
        parts.append(str(x.get('words') or ''))
    audit_only = [plain(str(x.get('words') or '')) for x in v.get('quoted_by_his_audit_only') or []]
    return norm(' '.join(parts)).replace('\u2019', "'"), [a for a in audit_only if a]


def quotes(text):
    """Double-quoted passages of 25 to 600 characters. The marks are paired in order within a line: before
    23 Dec 2026 a short quotation made the text between two quotations look like a quotation itself."""
    out = []
    for line in text.split('\n'):
        parts = line.split('"')
        for i in range(1, len(parts) - 1, 2):
            if 25 <= len(parts[i]) <= 600:
                out.append(parts[i])
    return out


def not_his(gov, ow, audit_only):
    """Quotations on the governance page that no record holds, and those that only his audit gives as his."""
    unknown, labelled = {}, {}
    for q in quotes(gov):
        p = plain(q)
        if p in ow:
            continue
        if any(p in a or a in p for a in audit_only):
            labelled[h(q)] = q
        else:
            unknown[h(q)] = q
    return unknown, labelled


def claims(e, ledger, after=''):
    found = []

    def scan(where, obj):
        t = json.dumps(obj, ensure_ascii=False) if not isinstance(obj, str) else obj
        for m in CLAIM.finditer(t):
            found.append('%s: ...%s...' % (where, norm(t[max(0, m.start() - 90):m.end() + 110])))
    sess = sorted((s for s in (e.get('controller') or {}).get('sessions') or [] if isinstance(s, dict)),
                  key=lambda s: str(s.get('end_utc') or ''))[-40:]
    for s in sess:
        if str(s.get('end_utc') or '') >= after:
            scan('session %s' % s.get('end_utc'), {k: s.get(k) for k in ('outcome', 'stop', 'considered', 'resume_when')})
    for q in e.get('queue') or []:
        scan('task %s' % q.get('id'), {k: v for k, v in q.items() if k in ('task', 'waiting_for', 'done_when') or k.startswith('note')})
    scan('planner/next_discovery', (e.get('planner') or {}).get('next_discovery') or '')
    for en in (ledger or {}).get('entries') or []:
        v = en.get('volume') if isinstance(en.get('volume'), dict) else {}
        scan('ledger %s' % en.get('id'), {k: v.get(k) for k in ('ceiling', 'ten_times', 'next_step', 'blocked_by')})
        ce = v.get('ceiling') if isinstance(v.get('ceiling'), dict) else {}
        if ce.get('held_by') == 'owner':
            found.append('ledger %s: ceiling held_by owner: %s' % (en.get('id'), norm(str(ce.get('what')))[:160]))
    return found


def diff(now_c, old_sent):
    added, gone = [], 0
    for k, t in now_c.items():
        old = set(old_sent.get(k) or [])
        for s in sentences(t):
            if h(s) not in old:
                added.append((bool(SHAPE.search(s)), k, s))
        gone += len(old - set(h(s) for s in sentences(t)))
    added.sort(key=lambda x: (not x[0], x[1]))
    return added, gone


def against(rev, hours):
    """The reading that does not use the baseline: today's rule texts against the branch at an earlier revision."""
    note = None
    if rev is None:
        old = (git('rev-list', '-1', '--before=%d hours ago' % hours, 'HEAD') or '').strip()
        if not old:
            every = (git('rev-list', 'HEAD') or '').split()
            old = every[-1] if every else ''
            note = 'this clone does not reach %d hours back: read against the oldest commit it holds' % hours
        rev = old
    if not rev or git('cat-file', '-e', rev + '^{commit}') is None:
        print(json.dumps({'error': 'no revision to read against', 'asked': rev}))
        return 2
    when = (git('show', '-s', '--format=%cI', rev) or '').strip()
    c, e = corpus(Tree())
    c0, e0 = corpus(Tree(rev))
    added, gone = diff(c, {k: [h(s) for s in sentences(t)] for k, t in c0.items()})
    gov, gov0 = c.get('ops/GOVERNANCE.md', ''), c0.get('ops/GOVERNANCE.md', '')
    ow, audit_only = owner_words(Tree(), e)
    unknown, labelled = not_his(gov, ow, audit_only)
    ow0, audit_only0 = owner_words(Tree(rev), e0)
    unknown0, _ = not_his(gov0, ow0, audit_only0)
    newq = [q for k, q in unknown.items() if k not in unknown0]
    utc = when[:16].replace('+00:00', '') + 'Z' if when else ''
    cl = claims(e, Tree().json('ops/strategy/LEDGER.json', {}), after=(when[:16] + 'Z') if when else '')
    cl0 = set(claims(e0, Tree(rev).json('ops/strategy/LEDGER.json', {})))
    cl = [x for x in cl if x not in cl0]
    paths = [p for p in FILES + CODE + ['ops/procedure', 'ops/operator/owner-words-verified.json']]
    who = (git('log', '--format=%an: %s', '%s..HEAD' % rev, '--', *paths) or '').strip().split('\n')
    who = [w[:150] for w in who if w][:12]
    out = {'read_against': rev[:9], 'as_it_stood_at': when, 'note': note,
           'rule_text_sentences_new_or_changed': len(added),
           'of_them_shaped_like_a_restriction': sum(1 for a in added if a[0]),
           'sentences_removed': gone,
           'rule_texts_new': sorted(k for k in c if k not in c0), 'rule_texts_gone': sorted(k for k in c0 if k not in c),
           'quotations_no_record_of_his_words_holds': {'new': newq[:12], 'in_all': len(unknown)},
           'quotations_only_his_audit_gives_as_his': len(labelled),
           'records_that_newly_call_a_limit_the_owners': cl[-12:],
           'commits_that_touched_the_rule_files': who,
           'discrepancy': bool(newq or cl or any(a[0] for a in added)),
           'sentences': [{'restriction_shaped': a[0], 'where': a[1], 'text': a[2][:300]} for a in added[:24]],
           'read_me': 'discrepancy is true when a restriction-shaped sentence is new, a quotation is given as his that no '
                      'record holds, or a record newly calls a limit his. It is a prompt to read, not a verdict: a rule '
                      'the owner gave the same day shows here too, with his words in owner_decisions.'}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


def main():
    if '--against' in sys.argv or '--since-hours' in sys.argv:
        rev = sys.argv[sys.argv.index('--against') + 1] if '--against' in sys.argv else None
        hours = int(sys.argv[sys.argv.index('--since-hours') + 1]) if '--since-hours' in sys.argv else 26
        sys.exit(against(rev, hours))
    c, e = corpus(Tree())
    now = {k: sorted(set(h(s) for s in sentences(t))) for k, t in c.items()}
    gov = c.get('ops/GOVERNANCE.md', '')
    ow, audit_only = owner_words(Tree(), e)
    qnow, labelled = not_his(gov, ow, audit_only)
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
    added, gone = diff(c, base['sentences'])
    lost = [k for k in base['sentences'] if k not in c]
    newq = [q for k, q in qnow.items() if k not in set(base.get('quotations_not_found_in_his_recorded_words') or [])]
    out = {'baseline': base.get('accepted_utc'), 'baseline_note': base.get('accepted'),
           'new_or_changed_sentences': len(added), 'of_them_shaped_like_a_restriction': sum(1 for a in added if a[0]),
           'sentences_removed': gone, 'rule_texts_gone': lost,
           'new_quotations_in_GOVERNANCE_not_in_his_recorded_words': {'count': len(newq), 'first': newq[:25]},
           'quotations_only_his_audit_gives_as_his': len(labelled),
           'records_that_call_a_limit_the_owners': (lambda c_: {'count': len(c_), 'newest': c_[-25:]})(
               claims(e, Tree().json('ops/strategy/LEDGER.json', {}))),
           'sentences': [{'restriction_shaped': a[0], 'where': a[1], 'text': a[2][:420]} for a in added[:60]],
           'read_me': 'A new restriction the owner did not give is removed or goes to him as a RULE PROPOSAL. A limit is his '
                      'only where his own recorded sentence carries it (ops/GOVERNANCE.md, 22 December 2026). A changed rule '
                      'text is named in his next daily update, with who changed it and why.'}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    sys.exit(3 if (added or newq or lost) else 0)


if __name__ == '__main__':
    main()
