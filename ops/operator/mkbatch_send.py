# Builds one browser_batch (JSON) that sends the named emails from Gmail's own window with a throwing guard.
# Use: python3 mkbatch_send.py <tabId> <tag,tag,...> [opened]   (items are read from /tmp/r1/round1.json)
import json,sys
items={it['tag']:it for it in json.load(open('/tmp/r1/round1.json'))}
TAB=int(sys.argv[1]); tags=sys.argv[2].split(','); skip_nav_first = len(sys.argv)>3 and sys.argv[3]=='opened'
def guard(it, nolink=False):
    exp={'to':it['to'].lower(),'subj':it['subject'],'len':len(it['body']),'tag':it['tag']}
    link_check = ("if (/https?:|evanstonseniorcareguide\\.com\\//.test(t)) throw new Error('link in a no-link email');" if nolink
                  else "if (!t.includes('ref=' + exp.tag)) throw new Error('ref tag missing');")
    return ("(() => { const exp = "+json.dumps(exp,ensure_ascii=False)+"; const q = s => Array.from(document.querySelectorAll(s)); "
            "if (!document.title.includes('evanstonseniorcareguide@gmail.com')) throw new Error('title'); "
            "const from = q('input[name=\"from\"]').map(e => e.value); if (from.length && from[0] !== 'evanstonseniorcareguide@gmail.com') throw new Error('from'); "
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
    if not (i==0 and skip_nav_first):
        acts.append({"name":"navigate","input":{"url":it['url'],"tabId":TAB}})
        acts.append({"name":"computer","input":{"action":"wait","duration":7,"tabId":TAB}})
    acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":guard(it, nolink=(it.get('version')=='D'))}})
    acts.append({"name":"computer","input":{"action":"left_click","coordinate":[560,374],"tabId":TAB,"action_summary":"Sends the email "+tag+" to "+it['to']}})
    acts.append({"name":"computer","input":{"action":"wait","duration":7,"tabId":TAB}})
    acts.append({"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":SENT}})
json.dump(acts,open('/tmp/r1/batches/'+'_'.join(tags)+'.json','w'),ensure_ascii=False)
print(json.dumps(acts,ensure_ascii=False))
