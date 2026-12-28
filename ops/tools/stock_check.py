#!/usr/bin/env python3
"""Stock check for ready first contacts (ACQ-1482, 21 Dec 2026).

Usage (from the loop clone):  python3 ops/tools/stock_check.py [--until YYYY-MM-DD] [--quotes]

(1) Compares every ready email_draft/form_message's send_to, as an address in lower case,
    with every shipped item's send_to and with ops/state.json outreach.closed_addresses_sha256
    (first 16 hex of sha256 of the address). A domain hash is never enough on a shared domain.
(2) Flags items on a shared mail domain without address_sha256, and items whose domain_sha256
    is not the hash of send_to's mail domain (the case that let em-1217s01 through).
(3) With --quotes: fetches the URLs named in the item's section of its proposal file and looks
    for each quotation of the text's body there (curly quotes, entities and spaces normalised).
Prints JSON; changes nothing. Public file: prints tags, hashes and verdicts only, no addresses.
"""
import json, re, sys, hashlib, html, unicodedata, subprocess, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHARED = {'gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'aol.com', 'icloud.com', 'comcast.net',
          'att.net', 'sbcglobal.net', 'northwestern.edu', 'nm.org', 'illinois.gov', 'uchicago.edu', 'luc.edu'}
h16 = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
FENCE = chr(96) * 3          # the three backticks that open and close a text in a proposal file

def norm(s):
    s = unicodedata.normalize('NFKC', html.unescape(s))
    for a, b in [('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u2013', '-'), ('\u2014', '-'), ('\xa0', ' ')]:
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).lower()

_cache = {}
def page(u):
    if u not in _cache:
        p = subprocess.run(['curl', '-sL', '--max-time', '25', '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120', u], capture_output=True)
        _cache[u] = norm(p.stdout.decode('utf-8', 'ignore'))
    return _cache[u]

def section(item):
    try: t = open(os.path.join(ROOT, item['file'])).read()
    except Exception: return ''
    # 27 Dec 2026 (ESCG worker, lab: operations): the section ends at the next heading of the same or a
    # higher level. Before, a '### <tag>' section ran to the end of the file (the lookahead knew only '## '),
    # so outgoing() joined every later item's texts into this item's (answerers-to-listings-2026-12-28.md:
    # ans-0101 read 28 texts instead of 2).
    m = re.search(r'^(#{2,})[^\n]*' + re.escape(item['tag']) + r'\b.*?(?=^#{2,%d} |\Z)', t, re.S | re.M)
    if not m: return ''
    lvl = len(m.group(1))
    m = re.search(r'^#{%d}[^#\n][^\n]*' % lvl + re.escape(item['tag']) + r'\b.*?(?=^#{2,%d} |\Z)' % lvl, t, re.S | re.M)
    return m.group(0) if m else ''

def outgoing(item):
    """The text that would go out: the item's own text, or the fenced text of its section in its proposal file,
    or that file's '## Text' part. None when no text is found (the caller reports it; it is not a pass)."""
    b = item.get('text') or item.get('body')
    if isinstance(b, str) and b.strip(): return b
    if not item.get('file'): return None
    sec = section(item)
    if not sec:
        try: t = open(os.path.join(ROOT, item['file']), encoding='utf-8').read()
        except Exception: return None
        m = re.search(r'^## Text[^\n]*\n(.*?)(?=^## |^_ESCG|\Z)', t, re.S | re.M)
        if m and m.group(1).strip(): return m.group(1)
        sec = t
    blocks = re.findall(FENCE + r'[a-z]*\n(.*?)' + FENCE, sec, re.S)
    return '\n\n'.join(blocks) if blocks else None


# Words that belong to an offer or an arrangement. The default line is taken out before they are looked for.
COMMERCIAL = re.compile(r"\b(refer(?:s|red|ral|rals|ring)?|fees?|commissions?|compensat\w*|partner\w*|agreements?|contracts?|"
                        r"sponsor\w*|advertis\w*|pay(?:s|ing|ment|ments)?|paid|leads?|move-ins?|tours?|vacanc\w*|availability|"
                        r"discounts?|offers?|recommend\w*|clients?)\b", re.I)
OWN_PLACES = re.compile(r"westminster", re.I)      # the author's own workplace is never written to; its sister places: private table


def community_problems(i, body, D):
    """A message to a senior living community waits until its exact words have been released in the private table (row
    recSNqshsxI8U5qo6); the item then names the row of the release in 'released_row'. The only kind that may be ready is
    a request to check a line that a public record gives about that community. It links the page its line stands on (the
    disclosure stands on that page), and nothing in it is commercial. With 'material' it carries the policy's sentence
    on where the author works; without it, it does not say so. Which of the two is settled with the release."""
    out = []
    if not str(i.get('released_row') or '').startswith('rec'):
        return ["a message to a senior living community: on hold until its exact words are released (private table, row "
                "recSNqshsxI8U5qo6); the item then names the row of the release in released_row"]
    if i.get('credibility_rule') != 'resource verification request' or i.get('version') != 'verify':
        return ["a message to another senior living community that is not a request to check a public-record line: that stays on "
                "hold (private table, row recPtNEVHQBZsCpJb)"]
    if OWN_PLACES.search((i.get('org') or '') + ' ' + (i.get('send_to') or '')): out.append('the author never writes to his own workplace')
    if i.get('type') != 'email_draft': out.append("a community check is an email to an address the place prints; its sales forms are not used")
    if not i.get('send_to_page'): out.append('send_to_page is missing: the page that prints the address')
    if not i.get('line_on'): out.append('line_on is missing: the page the line stands on')
    if body is None: return out + ['the text was not found, so it was not checked']
    out += D.check(body, 'email', False, bool(i.get('material')), i.get('line_on'))
    m = COMMERCIAL.search(D._norm(body).replace(D.DEFAULT, ''))
    if m: out.append('a word of an offer or an arrangement in a community check: ' + m.group(0))
    return out


def held_kind(i, kinds):
    """growth.json, held_kinds: kinds of recipient that nothing goes to. A kind is released by taking its line out, on a
    row of the private table that says so; one item is released by naming that row in its 'released_row'."""
    if str(i.get('released_row') or '').startswith('rec'): return []
    t = ' '.join(str(i.get(k) or '') for k in ('org', 'class'))
    return ['kind of recipient on hold (private table, row %s)' % k['row'] for k in kinds if re.search(k['match'], t, re.I)]


def main():
    until = sys.argv[sys.argv.index('--until') + 1] if '--until' in sys.argv else '9999'
    quotes = '--quotes' in sys.argv
    g = json.load(open(os.path.join(ROOT, 'ops/growth.json')))
    st = json.load(open(os.path.join(ROOT, 'ops/state.json')))
    closed = set((st.get('outreach', {}).get('closed_addresses_sha256') or {}).get('list', []))
    shipped = {}
    for i in g['ready']:
        a = (i.get('send_to') or '').strip().lower()
        if '@' in a and i.get('status') == 'shipped': shipped.setdefault(a, []).append(i.get('tag'))
    out = []
    for i in g['ready']:
        if i.get('type') not in ('email_draft', 'form_message') or i.get('status') != 'ready': continue
        if (i.get('not_before_utc') or '')[:10] > until: continue
        a = (i.get('send_to') or '').strip().lower(); r = {'tag': i['tag'], 'problems': []}
        if '@' in a:
            d = a.split('@', 1)[1]
            if a in shipped: r['problems'].append('same mailbox as shipped ' + ','.join(shipped[a]))
            if h16(a) in closed: r['problems'].append('address closed for good')
            if d in SHARED and not i.get('address_sha256'): r['problems'].append('shared domain without address_sha256')
            if i.get('domain_sha256') and i['domain_sha256'] != h16(d) and d not in SHARED:
                r['problems'].append('domain_sha256 is not the mail domain hash')
        else:
            r['note'] = 'address read on the page at send time'
        if quotes:
            sec = section(i); body = (re.findall(r'```\n(.*?)```', sec, re.S) or [''])[0]
            # the organisation's pages, and the guide's own page (a text may quote the guide)
            urls = [u.rstrip('.:').split('?ref=')[0] for u in re.findall(r'https?://[^\s)\]>,;]+', sec)
                    if 'staterep' not in u]
            for q in re.findall(r'[\u201c"]([^\u201d"]{12,})[\u201d"]', body):
                nq = norm(q).strip(' .,"')
                if not any(nq in page(u) for u in urls): r['problems'].append('quotation not found: ' + q[:60])
        out.append(r)
    # Every text that is ready to go (a post, an email, a form message, a reply) is a general text: it does not name
    # Westminster Place, carries no employment sentence and links no tour request (ops/operator/disclosure_check.py).
    # A message to another senior living community is 'ready' only as a request to check a public-record line
    # (community_problems below); every other message of that class stays on hold.
    sys.path.insert(0, os.path.join(ROOT, 'ops', 'operator'))
    import disclosure_check as D
    KIND = {'post_text': 'fb', 'email_draft': 'email', 'form_message': 'form', 'reply_draft': 'reply',
            'followup_draft': 'email', 'newsletter_item': 'email'}
    seen = {r['tag']: r for r in out}
    read, unread = 0, []
    for i in g['ready']:
        if not isinstance(i, dict) or i.get('status') != 'ready' or i.get('type') not in KIND: continue
        body = outgoing(i)
        probs = []
        if body is None:
            unread.append(i.get('tag'))          # said in the output: a text that was not read has not passed
        elif not i.get('material'):
            read += 1
            probs = [p for p in D.check(body, KIND[i['type']], i.get('credibility'), False, i.get('line_on'))
                     if 'employ' in p or 'tour request' in p or 'Westminster' in p]
        if i.get('class') == 'senior living community':
            probs = community_problems(i, body, D)
        probs = probs + held_kind(i, g.get('held_kinds') or [])
        if probs:
            r = seen.get(i.get('tag'))
            if r is None:
                r = {'tag': i.get('tag'), 'problems': []}; out.append(r); seen[i.get('tag')] = r
            r['problems'] += probs
    bad = [r for r in out if r['problems']]
    print(json.dumps({'checked': len(out), 'with_problems': len(bad), 'items': bad,
                      'employment_rule': {'texts_read': read, 'texts_not_found': unread}}, indent=1, ensure_ascii=False))
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
