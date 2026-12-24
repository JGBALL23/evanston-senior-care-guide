#!/usr/bin/env python3
"""Organisations named on the guide's live pages (by the web domain a page links to),
how many pages cite each, and whether an email has ever gone to that mail domain.
Reads: a directory of built pages; ops/state.json and ops/growth.json of the state branch.
Writes nothing but its report. No network."""
import sys,re,json,hashlib,collections,os,html
from html.parser import HTMLParser
dist,prod=sys.argv[1],sys.argv[2]
OWN=('evanstonseniorcareguide.com',)
def h(d): return hashlib.sha256(d.encode()).hexdigest()[:16]
class P(HTMLParser):
    def __init__(s): super().__init__(); s.links=[]; s.cur=None; s.buf=[]; s.inmain=0; s.title=''; s.int=False; s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('footer','nav','script','style'): s.skip+=1
        if t=='title': s.int=True
        if t=='a' and a.get('href','').startswith('http') and not s.skip:
            s.cur=a['href']; s.buf=[]
    def handle_endtag(s,t):
        if t in('footer','nav','script','style') and s.skip: s.skip-=1
        if t=='title': s.int=False
        if t=='a' and s.cur:
            s.links.append((s.cur,' '.join(''.join(s.buf).split()))); s.cur=None
    def handle_data(s,d):
        if s.int: s.title+=d
        if s.cur: s.buf.append(d)
def reg(host):
    host=host.lower().split(':')[0]
    if host.startswith('www.'): host=host[4:]
    return host
pages={}
for root,_,fs in os.walk(dist):
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(root,f); slug='/'+os.path.relpath(root,dist).replace('\\','/')+'/'
        if slug=='/./': slug='/'
        if slug.startswith('/t/') or slug.startswith('/share-cards'): continue
        x=P(); x.feed(open(p,encoding='utf-8',errors='replace').read()); pages[slug]=x
dom=collections.defaultdict(lambda:{'pages':set(),'anchors':collections.Counter(),'urls':set()})
for slug,x in pages.items():
    for u,a in x.links:
        m=re.match(r'https?://([^/]+)(/[^#?]*)?',u)
        if not m: continue
        d=reg(m.group(1))
        if any(d.endswith(o) for o in OWN): continue
        dom[d]['pages'].add(slug); dom[d]['anchors'][a[:70]]+=1; dom[d]['urls'].add(u.split('#')[0])
st=json.load(open(os.path.join(prod,'ops/state.json'))); g=json.load(open(os.path.join(prod,'ops/growth.json')))
sent=set(a.get('domain_sha256') for a in st.get('actions',[]) if a.get('domain_sha256') and a.get('type') in('email','email_reply','form','reply') )
prepared=set(x.get('domain_sha256') for x in g.get('ready',[]) if x.get('domain_sha256') and x.get('status') in('ready','hold','banked'))
def variants(d):
    parts=d.split('.'); out={d}
    for i in range(1,len(parts)-1): out.add('.'.join(parts[i:]))
    return out
rows=[]
for d,v in dom.items():
    hs={h(x) for x in variants(d)}
    state='written to' if hs&sent else ('prepared' if hs&prepared else 'never asked')
    rows.append((len(v['pages']),d,state,v))
rows.sort(key=lambda r:(-r[0],r[1]))
out={'pages_read':len(pages),'domains':len(rows),'written_to':sum(1 for r in rows if r[2]=='written to'),'prepared':sum(1 for r in rows if r[2]=='prepared'),'never_asked':sum(1 for r in rows if r[2]=='never asked')}
if '--json' in sys.argv:
    print(json.dumps({'summary':out,'rows':[{'domain':d,'pages':n,'state':s,'anchor':v['anchors'].most_common(1)[0][0],'example_pages':sorted(v['pages'])[:4]} for n,d,s,v in rows]},ensure_ascii=False))
else:
    print(out)
    for n,d,s,v in rows:
        print(f"{n:3d} {s:12s} {d:44s} {v['anchors'].most_common(1)[0][0][:60]}")
