import json,sys
import os
import re
# SENDER (20 Dec 2026; the owner: "transition future outreach to our professional domain email while preserving all
# existing conversations"). The guard below THROWS unless the Gmail window and its From field belong to ONE expected
# address. That address is the guide's Gmail address, as before, unless the operator names the guide's domain
# address for this batch:   ESCG_FROM=<address on the guide's own domain> ITEMS=... python3 ops/operator/mkbatch_send.py ...
# (the domain address itself is kept in the private table, not in this repository). Only two senders exist: the Gmail
# address and an address on evanstonseniorcareguide.com; anything else stops here. One batch = one sender. An item
# may carry "sender"; if it names another address than the batch's, the batch is not built (a reply in an existing
# thread stays with the address the thread was written to). With ESCG_FROM unset the output is byte for byte what
# it was before this change. Procedure: ops/operator/sender-transition.md.
GMAIL='evanstonseniorcareguide@gmail.com'
FROM=os.environ.get('ESCG_FROM',GMAIL).strip().lower()
if FROM!=GMAIL and not re.fullmatch(r'[a-z0-9][a-z0-9._+-]*@evanstonseniorcareguide\.com',FROM):
    raise SystemExit('ESCG_FROM must be the guide\'s Gmail address or an address on evanstonseniorcareguide.com; got '+repr(FROM))
# SIGNATURE AND LIVE CHECK (the owner, 20 Dec 2026, 14:54 Chicago, option A): "Preserve my premium Gmail signature for
# emails I personally compose. Automatically remove it from automated outreach and replies" ... "If signature removal
# fails, block the send and report it." ... "Once I sign into [the domain address] in the operator's Chrome profile,
# verify the live configuration before activating professional-domain outreach." A DOMAIN batch therefore (1) runs
# strip-signature.js on the compose box before the guard (it throws, and nothing is sent, if the signature cannot be
# removed completely), (2) has its guard refuse any signature left in the box, and (3) is built only when
# ops/state.json records the live check as passed for this address (outreach.domain_live_check, gate 6 of
# sender-transition.md). ESCG_DRY_RUN=1 builds the live check itself: the same steps with NO Send click, then the
# draft is discarded. The Gmail address's batches are untouched by all of this (byte for byte as before).
SIGCHECK=''; DRY=os.environ.get('ESCG_DRY_RUN','')=='1'
FROMCHECK=("const from = q('input[name=\"from\"]').map(e => e.value); if (from.length && from[0] !== '"+FROM+"') throw new Error('from'); ")
if DRY and FROM==GMAIL: raise SystemExit('ESCG_DRY_RUN is the live check of the domain mailbox; name the domain address in ESCG_FROM')
if FROM!=GMAIL:
    import hashlib
    HERE=os.path.dirname(os.path.abspath(__file__))
    LIB=open(os.path.join(HERE,'strip-signature.js'),encoding='utf-8').read()
    # The domain account has a single sender identity, so Gmail leaves the compose window's hidden from field EMPTY there
    # (live check, 21 Dec 2026, 04:3xZ: no From selector, from=""). Empty is accepted only as the one and only from
    # field; any value must be the domain address. The title check above still ties the window to the domain account,
    # gate 6 records that Settings lists one "Send mail as" identity, and the first sent copy of each round is read back.
    FROMCHECK=("const from = q('input[name=\"from\"]').map(e => e.value); "
               "if (from.length > 1 || (from.length === 1 && from[0] !== '' && from[0] !== '"+FROM+"')) throw new Error('from'); ")
    SIGCHECK=("if (b.querySelector('[data-smartmail=\"gmail_signature\"], .gmail_signature, .gmail_signature_prefix, img, table')) "
              "throw new Error('signature present: send blocked'); ")
    if not DRY:
        st=os.environ.get('ESCG_STATE',os.path.join(HERE,'..','state.json'))
        lc=((json.load(open(st,encoding='utf-8')).get('outreach') or {}).get('domain_live_check') or {})
        if not (lc.get('passed') is True and lc.get('from_sha256_16')==hashlib.sha256(FROM.encode()).hexdigest()[:16]):
            raise SystemExit('the live check of the domain mailbox is not recorded as passed for this address '
                             '(ops/state.json outreach.domain_live_check; sender-transition.md, gate 6). Nothing built.')
def sigstep(it):
    return ("(() => {\n"+LIB+"\nconst b = oneBody('send'); const want = "+str(len(it['body']))+";\n"
            "const n = strip(b, want); const left = leftovers(b);\n"
            "if (left) throw new Error('SIGNATURE NOT REMOVED: ' + left + ' part(s) of it still in the email; send blocked');\n"
            "if (n) b.dispatchEvent(new InputEvent('input', {bubbles: true}));\n"
            "const len = b.innerText.length;\n"
            "if (len !== want) throw new Error('SIGNATURE CHECK FAILED: the body holds ' + len + ' characters, ' + want + ' expected ('"
            " + (n ? 'after removing the signature' : 'no marked signature found: an unmarked signature or a changed text') + '); send blocked');\n"
            "return 'SIGNATURE CHECK OK "+it['tag']+": ' + (n ? 'signature removed' : 'no signature present');\n})()")
DISCARD=("(() => { const d = Array.from(document.querySelectorAll('[role=\"button\"][aria-label^=\"Discard draft\"]'));\n"
         "if (d.length !== 1) return 'DRY RUN, NOTHING SENT. Discard button not found (' + d.length + '): discard the draft by hand, or delete it through the domain account tools';\n"
         "for (const t of ['mousedown', 'mouseup', 'click']) d[0].dispatchEvent(new MouseEvent(t, {bubbles: true, cancelable: true, view: window}));\n"
         "return 'DRY RUN, NOTHING SENT. Draft discarded'; })()")
FOCUS=("(() => { const bs = Array.from(document.querySelectorAll('div[aria-label=\"Message Body\"]'));\n"
       "if (bs.length !== 1) throw new Error('FOCUS: ' + bs.length + ' message boxes; send blocked'); const b = bs[0]; b.focus();\n"
       "const r = document.createRange(); r.selectNodeContents(b); r.collapse(false); const s = window.getSelection(); s.removeAllRanges(); s.addRange(r);\n"
       "if (!(document.activeElement === b || b.contains(document.activeElement))) throw new Error('FOCUS: the message box did not take the cursor; send blocked');\n"
       "return 'FOCUS OK: cursor in the message box'; })()")
CLOSED=("(() => 'DRY RUN, NOTHING SENT. Now check the domain account\\'s drafts (list_drafts): delete a draft \"' + "
        "document.querySelector('input[name=\"subjectbox\"]')?.value + '\" if it is still listed (Gmail\\'s full-window compose stays on screen after a discard)')()")
items={it['tag']:it for it in json.load(open(os.environ.get('ITEMS','/tmp/r1/round1.json')))}
TAB=int(sys.argv[1]); tags=sys.argv[2].split(','); skip_nav_first = len(sys.argv)>3 and sys.argv[3]=='opened'
def guard(it, nolink=False):
    exp={'to':it['to'].lower(),'subj':it['subject'],'len':len(it['body']),'tag':it['tag']}
    link_check = ("if (/https?:|evanstonseniorcareguide\\.com\\//.test(t)) throw new Error('link in a no-link email');" if nolink
                  else "if (!t.includes('ref=' + exp.tag)) throw new Error('ref tag missing');")
    return ("(() => { const exp = "+json.dumps(exp,ensure_ascii=False)+"; const q = s => Array.from(document.querySelectorAll(s)); "
            "if (!document.title.includes('"+FROM+"')) throw new Error('title'); "
            + FROMCHECK +
            "const rc = q('span[email]').map(e => (e.getAttribute('email')||'').toLowerCase()); if (rc.length !== 1 || rc[0] !== exp.to) throw new Error('recipient count ' + rc.length); "
            "const sb = document.querySelector('input[name=\"subjectbox\"]'); if (!sb || sb.value !== exp.subj) throw new Error('subject'); "
            "const b = document.querySelector('div[aria-label=\"Message Body\"]'); if (!b) throw new Error('no body'); const t = b.innerText; "
            + SIGCHECK +
            "if (t.length !== exp.len) throw new Error('body length ' + t.length + ' expected ' + exp.len); "
            + link_check +
            " if (t.includes('google.com/url')) throw new Error('google url'); "
            "if (!t.trim().endsWith('reply no.')) throw new Error('ending'); "
            "return 'GUARD OK ' + exp.tag; })()")
SENT=("(() => { const t = document.body.innerText; if (!/Your message has been sent|Message sent/.test(t)) throw new Error('NOT CONFIRMED SENT: ' + t.slice(0,80)); return 'SENT OK'; })()")
acts=[]
for i,tag in enumerate(tags):
    it=items[tag]
    if it.get('sender') and it['sender'].strip().lower()!=FROM: raise SystemExit('item '+tag+' is marked for another sender than this batch; nothing built')
    if not (i==0 and skip_nav_first):
        acts.append({"name":"navigate","input":{"url":it['url'],"tabId":TAB}})
        acts.append({"name":"computer","input":{"action":"wait","duration":7,"tabId":TAB}})
    if FROM!=GMAIL:
        acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":sigstep(it)}})
    acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":guard(it, nolink=(it.get('version')=='D'))}})
    if FROM!=GMAIL:
        # the domain account's compose window is sent with Gmail's own key (ctrl+Return, as the operator's send kit does),
        # not with screen coordinates measured in the Gmail account's window; the step puts the cursor in the message box
        acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":FOCUS}})
    if DRY:
        acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":DISCARD}})
        acts.append({"name":"computer","input":{"action":"wait","duration":3,"tabId":TAB}})
        acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":CLOSED}})
        continue
    if FROM==GMAIL:
        acts.append({"name":"computer","input":{"action":"left_click","coordinate":[560,374],"tabId":TAB,"action_summary":"Sends the email "+tag+" to "+it['to']+("" if FROM==GMAIL else " from "+FROM)}})
    else:
        acts.append({"name":"computer","input":{"action":"key","text":"ctrl+Return","tabId":TAB,"action_summary":"Sends the email "+tag+" to "+it['to']+" from "+FROM}})
    acts.append({"name":"computer","input":{"action":"wait","duration":7,"tabId":TAB}})
    acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":SENT}})
bd=os.path.join(os.path.dirname(os.environ.get('ITEMS','/tmp/r1/round1.json')),'batches'); os.makedirs(bd,exist_ok=True)
json.dump(acts,open(os.path.join(bd,('dryrun_' if DRY else '')+'_'.join(tags)+'.json'),'w'),ensure_ascii=False)
print(json.dumps(acts,ensure_ascii=False))
