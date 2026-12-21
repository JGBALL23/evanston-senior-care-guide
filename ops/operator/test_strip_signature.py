import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
# Offline test of the signature removal (owner's decision of 20 Dec 2026, option A). Builds a DOMAIN batch and the
# reply steps with the real scripts, then runs every JavaScript step in headless Chrome against mock Gmail compose and
# reply boxes: the signature as Gmail inserts it (several spacer shapes, the "-- " line, wrappers, two copies), no
# signature, markup Gmail might change to, a plain-text signature, two open boxes, a signature that comes back between
# the steps, quoted mail that carries someone else's signature and images. Every case states what must happen;
# "blocked" cases must THROW before the Send click. Needs google-chrome (or CHROME=<path>).
# usage: python3 -I ops/operator/test_strip_signature.py        (SIG_FILE=<html> also runs the cases with that signature)
HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME') or shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
if not CHROME:
    raise SystemExit('SKIPPED: no headless Chrome on this machine (set CHROME=<path>)')
DOM = 'someone@evanstonseniorcareguide.com'   # a stand-in: the real outreach address is never written into this repository
# the shape of the owner's signature of 20 Dec 2026 as Gmail stores it (contact line replaced by the stand-in)
SIG = ('<div dir="ltr" class="gmail_signature" data-smartmail="gmail_signature"><div dir="ltr"><table cellpadding="0" '
       'cellspacing="0" border="0" width="340"><tbody><tr><td><table width="100%"><tbody><tr><td width="75">'
       '<a href="https://evanstonseniorcareguide.com/" target="_blank"><img src="favicon-180.png" width="62" height="62" alt="ESCG"></a>'
       '</td><td><div>Joseph Gonzales</div><div>Founder</div><div><a href="https://evanstonseniorcareguide.com/" target="_blank">'
       'Evanston Senior Care Guide</a></div><div><a href="mailto:' + DOM + '" target="_blank">' + DOM + '</a></div></td></tr>'
       '</tbody></table></td></tr><tr><td><div>Find the right level of senior care.</div><table width="100%"><tbody><tr>'
       '<td bgcolor="#173F36"><a href="https://evanstonseniorcareguide.com/#assessment" target="_blank">Start the free assessment '
       '<span>\u2192</span></a></td></tr></tbody></table><div>6 questions \u00b7 30 sec to start \u00b7 No email needed</div></td>'
       '</tr></tbody></table></div></div>')
BODY = ("Hello,\n\nI'm writing to ask whether our line about your office is right: "
        "https://evanstonseniorcareguide.com/sourcing/?ref=em-x1\n\n"
        "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.\n\n"
        "Joseph Gonzales\nEvanston Senior Care Guide\n\nP.S. If you would rather I not write again, reply no.")
BODY_D = ("Hello,\n\nMay I send you the link? A one-word yes is enough.\n\n"
          "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.\n\n"
          "Joseph Gonzales\nEvanston Senior Care Guide\n\nP.S. If you would rather I not write again, reply no.")
ITEMS = [{'tag': 'em-x1', 'to': 'office@example.org', 'subject': 'Is our line about you right?', 'body': BODY, 'url': 'about:blank'},
         {'tag': 'em-x2', 'to': 'office@example.org', 'subject': 'Is our line about you right?', 'body': BODY.replace('em-x1', 'em-x2') + '\n', 'url': 'about:blank'},
         {'tag': 'em-x3', 'to': 'desk@example.net', 'subject': 'One question', 'body': BODY_D, 'url': 'about:blank', 'version': 'D'}]
tmp = tempfile.mkdtemp()
json.dump(ITEMS, open(os.path.join(tmp, 'items.json'), 'w'))
import hashlib
json.dump({'outreach': {'domain_live_check': {'passed': True, 'from_sha256_16': hashlib.sha256(DOM.encode()).hexdigest()[:16]}}},
          open(os.path.join(tmp, 'state.json'), 'w'))
env = dict(os.environ, ESCG_FROM=DOM, ITEMS=os.path.join(tmp, 'items.json'), ESCG_STATE=os.path.join(tmp, 'state.json'))
acts = json.loads(subprocess.run([sys.executable, '-I', os.path.join(HERE, 'mkbatch_send.py'), '1', 'em-x1,em-x2,em-x3'],
                                 env=env, check=True, capture_output=True, text=True).stdout)
js = [a['input']['text'] for a in acts if a['name'] == 'javascript_tool']
step = {}
for tag in ('em-x1', 'em-x2', 'em-x3'):
    step[tag] = ([t for t in js if 'SIGNATURE CHECK OK ' + tag in t][0], [t for t in js if "GUARD OK" in t and '"tag": "' + tag + '"' in t][0])
reply = {w: subprocess.run([sys.executable, '-I', os.path.join(HERE, 'mkreply_pretype.py'), w], check=True,
                           capture_output=True, text=True).stdout for w in ('pretype', 'presend')}
def lines(body):           # how Gmail fills a compose box from the link: text and <br> (the guard's exact length relies on it)
    return html.escape(body).replace('\n', '<br>')
def blocks(body):
    return ''.join('<div>' + (html.escape(l) if l else '<br>') + '</div>' for l in body.split('\n'))
QUOTE = ('<div class="gmail_quote"><div class="gmail_attr">On Mon, Dec 21, 2026 a partner wrote:<br></div>'
         '<blockquote class="gmail_quote">Thank you for asking. Yes, please send it.<div class="gmail_signature" '
         'data-smartmail="gmail_signature">Their Office<br><img src="their-logo.png"><table><tbody><tr><td>their footer</td>'
         '</tr></tbody></table></div></blockquote></div>')
def run_cases(sig, label):
    S = sig
    C = []  # (name, kind, editor html, steps, expect, extra)
    s1, g1 = step['em-x1']; s2, g2 = step['em-x2']; s3, g3 = step['em-x3']
    C.append(('new email: text lines, Gmail spacer, signature', 'compose', lines(BODY) + '<br clear="all"><div><br></div><br>' + S, [s1, g1], 'GUARD OK', BODY))
    C.append(('new email: spacer as on his own drafts (blocks)', 'compose', lines(BODY) + '<div><br clear="all"></div><div><br></div><br>' + S, [s1, g1], 'GUARD OK', BODY))
    C.append(('new email: signature inside a wrapper with a blank line', 'compose', lines(BODY) + '<div><br>' + S + '</div>', [s1, g1], 'GUARD OK', BODY))
    C.append(('new email: Gmail\'s "-- " prefix element', 'compose', lines(BODY) + '<br clear="all"><div><br></div><span class="gmail_signature_prefix">-- </span><br>' + S, [s1, g1], 'GUARD OK', BODY))
    C.append(('new email: plain "-- " line inside one wrapper', 'compose', '<div dir="ltr">' + lines(BODY) + '<br clear="all"><div><br></div>-- <br>' + S + '</div>', [s1, g1], 'GUARD OK', BODY))
    C.append(('new email: no signature at all', 'compose', lines(BODY), [s1, g1], 'GUARD OK', BODY))
    C.append(('new email: the hidden sender field is empty (one identity, as seen live on 21 Dec)', 'compose', lines(BODY), [s1, g1], 'GUARD OK', BODY))
    C.append(('BLOCK: the hidden sender field holds another address', 'compose', lines(BODY), [s1, g1], 'THROWS from', None))
    C.append(('new email: the signature twice', 'compose', lines(BODY) + '<div><br></div>' + S + '<br>' + S, [s1, g1], 'GUARD OK', BODY))
    C.append(('new email: body ends with a blank line of its own', 'compose', lines(BODY.replace('em-x1', 'em-x2') + '\n') + '<br clear="all"><div><br></div><br>' + S, [s2, g2], 'GUARD OK', BODY.replace('em-x1', 'em-x2') + '\n'))
    C.append(('new email: no-link version D', 'compose', lines(BODY_D) + '<br clear="all"><div><br></div><br>' + S, [s3, g3], 'GUARD OK', BODY_D))
    C.append(('BLOCK: signature in markup Gmail no longer marks', 'compose', lines(BODY) + '<div><br></div>' + S.replace('gmail_signature', 'x_sig'), [s1, g1], 'THROWS SIGNATURE NOT REMOVED', None))
    C.append(('BLOCK: a plain-text signature without any mark', 'compose', lines(BODY) + '<br><br>Joseph Gonzales<br>Founder', [s1, g1], 'THROWS SIGNATURE CHECK FAILED: the body holds', None))
    C.append(('BLOCK: two compose boxes open', 'compose2', lines(BODY) + '<br><br>' + S, [s1, g1], 'THROWS SIGNATURE CHECK FAILED: 2 message boxes', None))
    C.append(('BLOCK: the signature comes back before the guard', 'compose', lines(BODY) + '<br><br>' + S, [s1, 'REINSERT', g1], 'THROWS signature present', None))
    C.append(('control: a body kept as one block per line is refused (the guard holds Gmail to its text-and-break shape)', 'compose', blocks(BODY), [s1, g1], 'THROWS SIGNATURE CHECK FAILED: the body holds', None))
    pre, post = reply['pretype'], reply['presend']
    C.append(('reply: signature and "-- " above quoted mail that has its own signature and images', 'reply',
              '<div><br></div><div><br clear="all"></div><div><br></div><span class="gmail_signature_prefix">-- </span><br>' + S + QUOTE,
              [pre, 'TYPE', 'RESPACER', post], 'NO SIGNATURE IN THE REPLY', 'Thank you, here is the link.'))
    C.append(('reply: as seen live on 21 Dec (cursor line, spacer, hint, signature, quote added by Gmail later)', 'reply',
              '<div><br></div><div><br clear="all"></div><div>Press / for Help me write</div>' + S, [pre, 'UNHINT', 'TYPE', 'RESPACER', post], 'NO SIGNATURE IN THE REPLY', 'Thank you, here is the link.'))
    C.append(('reply: no signature', 'reply', '<div><br></div>' + QUOTE, [pre, 'TYPE', post], 'NO SIGNATURE IN THE REPLY', 'Thank you, here is the link.'))
    C.append(('reply: signature below the quoted mail', 'reply', '<div><br></div>' + QUOTE + '<br>' + S, [pre, 'TYPE', post], 'NO SIGNATURE IN THE REPLY', 'Thank you, here is the link.'))
    C.append(('BLOCK reply: unmarked signature outside the quote', 'reply', '<div><br></div>' + S.replace('gmail_signature', 'x_sig') + QUOTE, [pre], 'THROWS SIGNATURE NOT REMOVED', None))
    C.append(('BLOCK reply: the box already holds text', 'reply', '<div>Some text</div>' + S + QUOTE, [pre], 'THROWS REPLY BOX NOT EMPTY', None))
    C.append(('BLOCK reply: the signature comes back before sending', 'reply', '<div><br></div>' + S + QUOTE, [pre, 'TYPE', 'REINSERT', post], 'THROWS SIGNATURE PRESENT', None))
    C.append(('BLOCK reply: two reply boxes open', 'reply2', '<div><br></div>' + S + QUOTE, [pre], 'THROWS SIGNATURE CHECK FAILED: 2 message boxes', None))
    page_cases = []
    for name, kind, ed, steps, expect, extra in C:
        box = '<div aria-label="Message Body" contenteditable="true" role="textbox" style="width:600px">' + ed + '</div>'
        if kind.endswith('2'):
            box += '<div aria-label="Message Body" contenteditable="true" role="textbox"><br></div>'
        doc = ('<!doctype html><html><head><meta charset="utf-8"><title>Compose Mail - ' + DOM + ' - Evanston Senior Care Guide Mail</title>'
               '<style>body{font:14px Arial}</style></head><body><span email="office@example.org">Office</span>'
               '<span email="desk@example.net" style="display:none"></span>'
               '<input name="subjectbox" value="Is our line about you right?">' + box + '</body></html>')
        if 'sender field is empty' in name:
            doc = doc.replace('<input name="subjectbox"', '<input type="hidden" name="from" value=""><input name="subjectbox"')
        if 'another address' in name:
            doc = doc.replace('<input name="subjectbox"', '<input type="hidden" name="from" value="evanstonseniorcareguide@gmail.com"><input name="subjectbox"')
        page_cases.append({'name': name, 'kind': kind, 'doc': doc, 'steps': steps, 'expect': expect, 'extra': extra, 'sig': S})
    # em-x3 is written to desk@example.net with its own subject: give that case its own recipient and subject
    for pc in page_cases:
        if pc['steps'] and pc['steps'][0] == s3:
            pc['doc'] = (pc['doc'].replace('<span email="office@example.org">Office</span><span email="desk@example.net" style="display:none"></span>',
                                           '<span email="desk@example.net">Desk</span>')
                         .replace('value="Is our line about you right?"', 'value="One question"'))
        elif pc['kind'].startswith('compose'):
            pc['doc'] = pc['doc'].replace('<span email="desk@example.net" style="display:none"></span>', '')
    runner = r"""
const cases = %s;
const out = [];
async function one(c) {
  const f = document.createElement('iframe'); f.style.width = '800px'; f.style.height = '900px';
  const loaded = new Promise(r => f.onload = r); f.srcdoc = c.doc; document.body.appendChild(f); await loaded;
  const w = f.contentWindow, d = f.contentDocument;
  const quoteImgsBefore = d.querySelectorAll('.gmail_quote img, .gmail_quote table, .gmail_quote .gmail_signature').length;
  let last = '', threw = false;
  for (const s of c.steps) {
    if (s === 'REINSERT') { const b = d.querySelector('div[aria-label="Message Body"]'); const t = d.createElement('div'); t.innerHTML = c.sig; b.appendChild(t.firstChild); continue; }
    if (s === 'RESPACER') { const b = d.querySelector('div[aria-label="Message Body"]'); const sp = d.createElement('div'); sp.innerHTML = '<br clear="all">'; const q = b.querySelector('.gmail_quote'); b.insertBefore(sp, q && q.parentNode === b ? q : null); continue; }
    if (s === 'UNHINT') { const b = d.querySelector('div[aria-label="Message Body"]'); Array.from(b.children).filter(e => e.textContent === 'Press / for Help me write').forEach(e => e.remove()); continue; }
    if (s === 'TYPE') { const b = d.querySelector('div[aria-label="Message Body"]'); b.focus(); d.execCommand('insertText', false, c.extra); continue; }
    try { last = String(w.eval(s)); } catch (e) { last = 'THROWS ' + e.message; threw = true; break; }
  }
  const b = d.querySelector('div[aria-label="Message Body"]');
  const clone = b.cloneNode(true); clone.querySelectorAll('.gmail_quote, blockquote').forEach(e => e.remove());
  const qs = Array.from(b.querySelectorAll('.gmail_quote, blockquote')); qs.forEach(q => q.style.display = 'none');
  const replyText = b.innerText; qs.forEach(q => q.style.display = '');
  out.push({name: c.name, kind: c.kind, expect: c.expect, extra: c.extra, last, threw, replyText,
            text: b.innerText, outsideQuote: clone.textContent,
            quoteKept: d.querySelectorAll('.gmail_quote img, .gmail_quote table, .gmail_quote .gmail_signature').length === quoteImgsBefore,
            ownSigLeft: Array.from(b.querySelectorAll('.gmail_signature, [data-smartmail], .gmail_signature_prefix, img, table')).filter(e => !e.closest('.gmail_quote, blockquote')).length});
  f.remove();
}
(async () => { for (const c of cases) await one(c); document.getElementById('out').textContent = JSON.stringify(out); })();
""" % json.dumps(page_cases)
    page = os.path.join(tmp, 'cases.html')
    open(page, 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"></head><body><pre id="out">PENDING</pre><script>' + runner + '</script></body></html>')
    dom = subprocess.run([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--allow-file-access-from-files',
                          '--virtual-time-budget=20000', '--dump-dom', 'file://' + page], capture_output=True, text=True, timeout=120).stdout
    m = re.search(r'<pre id="out">(.*?)</pre>', dom, re.S)
    res = json.loads(html.unescape(m.group(1))) if m and m.group(1) != 'PENDING' else None
    if res is None:
        print('FAIL ' + label + ': the browser did not finish the cases'); return 1
    fails = 0
    for r in res:
        ok = r['last'].startswith(r['expect']) if r['expect'].startswith('THROWS') else (not r['threw'] and r['last'].startswith(r['expect']))
        notes = []
        if ok and not r['threw'] and r['kind'].startswith('compose'):
            if r['text'] != r['extra']: ok = False; notes.append('text differs from the prepared body: ' + json.dumps(r['text'][-80:]))
            if r['ownSigLeft']: ok = False; notes.append('signature parts left: %d' % r['ownSigLeft'])
            if not r['text'].rstrip('\n').endswith('reply no.'): ok = False; notes.append('opt-out line is not last')
            if r['text'].count('Joseph Gonzales\nEvanston Senior Care Guide') != 1: ok = False; notes.append('name lines not exactly once')
            if r['text'].count('currently receives no referral fees or commissions.') != 1: ok = False; notes.append('default line not exactly once')
        if ok and not r['threw'] and r['kind'].startswith('reply'):
            if r['outsideQuote'].strip() != r['extra']: ok = False; notes.append('reply text outside the quote is ' + json.dumps(r['outsideQuote'][:80]))
            if r['replyText'].rstrip('\n') != r['extra'] or r['replyText'].count('\n') > 1: ok = False; notes.append('typed reply carries blank lines: ' + json.dumps(r['replyText'][:80]))
            if not r['quoteKept']: ok = False; notes.append('the quoted mail was changed')
            if r['ownSigLeft']: ok = False; notes.append('signature parts left: %d' % r['ownSigLeft'])
        if r['threw'] and not r['quoteKept']: ok = False; notes.append('the quoted mail was changed')
        fails += 0 if ok else 1
        print(('PASS ' if ok else 'FAIL ') + label + ' | ' + r['name'] + '  ->  ' + r['last'][:110] + ('  [' + '; '.join(notes) + ']' if notes else ''))
    return fails
fails = run_cases(SIG, 'stand-in signature')
if os.environ.get('SIG_FILE'):
    real = open(os.environ['SIG_FILE'], encoding='utf-8').read()
    while real.count('<div') < real.count('</div>') and real.rstrip().endswith('</div>'):
        real = real.rstrip()[:-len('</div>')]
    fails += run_cases(real, 'signature from SIG_FILE')
# the batch itself: a domain batch runs the removal step right before the guard, the guard right before the Send click
kinds = []
for a in acts:
    t = a['input'].get('text', '')
    kinds.append('SIG' if 'SIGNATURE CHECK OK' in t else 'GUARD' if 'GUARD OK' in t else 'FOCUS' if 'FOCUS OK' in t else 'SEND' if a['input'].get('action') in ('left_click', 'key') else a['name'])
order_ok = all(kinds[i - 3:i] == ['SIG', 'GUARD', 'FOCUS'] for i, k in enumerate(kinds) if k == 'SEND') and kinds.count('SEND') == 3 and not any(a['input'].get('action') == 'left_click' for a in acts)
print(('PASS' if order_ok else 'FAIL') + ' batch order: every send (ctrl+Return, no screen coordinates) comes right after the removal step, the guard and the focus step (' + ' '.join(kinds[:8]) + ' ...)')
fails += 0 if order_ok else 1
print('OVERALL: ' + ('ALL PASS' if not fails else '%d FAILED' % fails))
sys.exit(1 if fails else 0)
