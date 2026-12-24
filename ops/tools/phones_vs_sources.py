#!/usr/bin/env python3
"""Phone numbers on live guides against their own cited sources (ESCG worker ACQ-1612, 24 Dec 2026).

Usage: python3 -I ops/tools/phones_vs_sources.py  (expects a built clone of main at /tmp/site; caches in /tmp/ph/cache)
Prints counts; writes /tmp/ph/notfound.json (slug, number, context). Digits are compared with every
non-digit removed, so formats do not matter. A source that answers with a stub (bot wall, JS app,
XFA form) shows as unread: read those by hand (an XFA form keeps its text in its compressed streams)."""
PAGES='/tmp/site/_dist/guides'
CACHE='/tmp/ph/cache'; os.makedirs(CACHE, exist_ok=True)
def text_of_html(t):
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>',' ',t))
PH=re.compile(r'(?<!\d)\(?(\d{3})\)?[\s.\-‑–]?(\d{3})[\s.\-‑–](\d{4})(?!\d)')
def fetch(url):
    f=os.path.join(CACHE,hashlib.sha1(url.encode()).hexdigest())
    if os.path.exists(f+'.txt'): return open(f+'.txt').read()
    r=subprocess.run(['curl','-sL','--max-time','25','-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36','-o',f,'-w','%{http_code} %{content_type}',url],capture_output=True,text=True)
    code=r.stdout
    txt=''
    try:
        if os.path.exists(f):
            b=open(f,'rb').read()
            if b[:4]==b'%PDF':
                txt=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
            else:
                txt=text_of_html(b.decode('utf-8','ignore'))
    except Exception as e: txt=''
    txt='HTTP '+code+'\n'+txt
    open(f+'.txt','w').write(txt); return txt
guides={}
for d in sorted(glob.glob(PAGES+'/*/index.html')):
    slug=d.split('/')[-2]; t=open(d).read()
    i=t.find('<h2 class="res__h">Sources</h2>')
    srcs=re.findall(r'href="(https?://[^"]+)"',t[i:t.find('</section>',i)]) if i>=0 else []
    body=t[:i] if i>=0 else t
    body=re.sub(r'<a [^>]*href="tel:[^"]*"','<a ',body)
    txt=text_of_html(body)
    phones=sorted({''.join(m.groups()) for m in PH.finditer(txt)})
    guides[slug]=(phones,srcs,txt)
urls=sorted({u for p,s,t in guides.values() for u in s})
with cf.ThreadPoolExecutor(12) as ex: res=dict(zip(urls,ex.map(fetch,urls)))
out=[]
for slug,(phones,srcs,txt) in guides.items():
    digs={u:re.sub(r'\D','',res[u].split('\n',1)[1] if '\n' in res[u] else '') for u in srcs}
    unread=[u for u in srcs if not res[u].startswith('HTTP 200') or len(digs[u])<20]
    for p in phones:
        hit=[u for u in srcs if p in digs[u]]
        if not hit:
            m=re.search(r'.{0,160}'+p[:3]+r'\D{0,3}'+p[3:6]+r'\D{0,3}'+p[6:]+r'.{0,80}',txt,re.S)
            out.append({"slug":slug,"phone":p,"unread_sources":len(unread),"sources":len(srcs),"context":re.sub(r'\s+',' ',m.group(0)) if m else ''})
json.dump(out,open('/tmp/ph/notfound.json','w'),indent=1)
print('guides',len(guides),'urls',len(urls),'phones',sum(len(v[0]) for v in guides.values()),'not found',len(out))
