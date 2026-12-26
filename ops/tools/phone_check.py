# Phone numbers on built guides vs the pages each guide cites (ESCG worker, 26 Dec 2026).
# Usage: python3 ops/tools/phone_check.py <clone of main or drafts>. Writes /tmp/phone-check-report.json:
# each number in a guide body that is on none of its readable cited pages. A hit is a lead, not a defect:
# read the page yourself (many cited hosts refuse automated reading; XFA PDFs have no text).
import re,html,os,json,hashlib,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
site=sys.argv[1]; out={}
def text(h):
    h=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',h,flags=re.S|re.I)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h)))
PH=re.compile(r'(?<![\d-])(?:1[-. ])?\(?(\d{3})\)?[-. ](\d{3})[-. ](\d{4})(?!\d)')
guides={}
for slug in sorted(os.listdir(f'{site}/_dist/guides')):
    f=f'{site}/_dist/guides/{slug}/index.html'
    if not os.path.exists(f): continue
    h=open(f).read()
    # body before Sources
    i=h.lower().rfind('>sources<')
    body=text(h[:i] if i>0 else h)
    srcpart=h[i:] if i>0 else ''
    urls=sorted(set(u for u in re.findall(r'href="(https?://[^"]+)"',srcpart) if 'evanstonseniorcareguide' not in u))
    nums=sorted(set(''.join(m.groups()) for m in PH.finditer(body)))
    guides[slug]=(nums,urls)
allurls=sorted({u for n,us in guides.values() for u in us})
os.makedirs('/tmp/phone-check-cache',exist_ok=True)
def fetch(u):
    p='/tmp/phone-check-cache/'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(p):
        r=subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0','-o',p+'.raw','-w','%{http_code}',u],capture_output=True,text=True)
        code=r.stdout.strip()
        raw=open(p+'.raw','rb').read() if os.path.exists(p+'.raw') else b''
        if raw[:4]==b'%PDF':
            t=subprocess.run(['pdftotext','-q',p+'.raw','-'],capture_output=True).stdout.decode('utf8','ignore') if subprocess.run(['which','pdftotext'],capture_output=True).returncode==0 else ''
        else: t=text(raw.decode('utf8','ignore'))
        open(p,'w').write(json.dumps({'code':code,'digits':re.sub(r'\D','',t),'len':len(t)}))
    return u,json.load(open(p))
with ThreadPoolExecutor(12) as ex: res=dict(ex.map(fetch,allurls))
rep=[]
for slug,(nums,urls) in guides.items():
    readable=[u for u in urls if res[u]['code']=='200' and res[u]['len']>500]
    for n in nums:
        hit=[u for u in readable if n in res[u]['digits'] or n[3:] in res[u]['digits'] and n[:3] in res[u]['digits']]
        if not any(n in res[u]['digits'] for u in readable):
            rep.append({'slug':slug,'num':n,'readable':len(readable),'cited':len(urls)})
json.dump(rep,open('/tmp/phone-check-report.json','w'),indent=1)
print(len(guides),'guides',len(allurls),'urls',sum(1 for u in allurls if res[u]['code']!='200'),'unreadable; numbers not on any readable cited page:',len(rep))
