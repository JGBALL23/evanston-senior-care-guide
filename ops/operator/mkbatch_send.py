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
items={it['tag']:it for it in json.load(open(os.environ.get('ITEMS','/tmp/r1/round1.json')))}
TAB=int(sys.argv[1]); tags=sys.argv[2].split(','); skip_nav_first = len(sys.argv)>3 and sys.argv[3]=='opened'
def guard(it, nolink=False):
    exp={'to':it['to'].lower(),'subj':it['subject'],'len':len(it['body']),'tag':it['tag']}
    link_check = ("if (/https?:|evanstonseniorcareguide\\.com\\//.test(t)) throw new Error('link in a no-link email');" if nolink
                  else "if (!t.includes('ref=' + exp.tag)) throw new Error('ref tag missing');")
    return ("(() => { const exp = "+json.dumps(exp,ensure_ascii=False)+"; const q = s => Array.from(document.querySelectorAll(s)); "
            "if (!document.title.includes('"+FROM+"')) throw new Error('title'); "
            "const from = q('input[name=\"from\"]').map(e => e.value); if (from.length && from[0] !== '"+FROM+"') throw new Error('from'); "
            "const rc = q('span[email]').map(e => (e.getAttribute('email')||'').toLowerCase()); if (rc.length !== 1 || rc[0] !== exp.to) throw new Error('recipient count ' + rc.length); "
            "const sb = document.querySelector('input[name=\"subjectbox\"]'); if (!sb || sb.value !== exp.subj) throw new Error('subject'); "
            "const b = document.querySelector('div[aria-label=\"Message Body\"]'); if (!b) throw new Error('no body'); const t = b.innerText; "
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
    acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":guard(it, nolink=(it.get('version')=='D'))}})
    acts.append({"name":"computer","input":{"action":"left_click","coordinate":[560,374],"tabId":TAB,"action_summary":"Sends the email "+tag+" to "+it['to']+("" if FROM==GMAIL else " from "+FROM)}})
    acts.append({"name":"computer","input":{"action":"wait","duration":7,"tabId":TAB}})
    acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":SENT}})
bd=os.path.join(os.path.dirname(os.environ.get('ITEMS','/tmp/r1/round1.json')),'batches'); os.makedirs(bd,exist_ok=True)
json.dump(acts,open(os.path.join(bd,'_'.join(tags)+'.json'),'w'),ensure_ascii=False)
print(json.dumps(acts,ensure_ascii=False))
