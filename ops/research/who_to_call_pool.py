import re,json,hashlib,glob,collections
from urllib.parse import urlparse
st=json.load(open('/tmp/loop/ops/state.json'))
gr=json.load(open('/tmp/loop/ops/growth.json'))
hs=set()
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if 'sha256' in k and isinstance(v,str): hs.add(v[:16])
            walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(st); walk(gr)
grtxt=json.dumps(gr)+json.dumps(st)
res=collections.defaultdict(set)
for p in sorted(glob.glob('/tmp/site/_dist/guides/*who-to-call/index.html')):
    page=p.split('/')[-2]
    h=open(p).read()
    for u in re.findall(r'href="(https?://[^"]+)"',h):
        d=urlparse(u).netloc.lower()
        if d.startswith('www.'): d=d[4:]
        if 'evanstonseniorcareguide' in d: continue
        res[d].add(page)
out=[]
for d,pages in sorted(res.items()):
    hh=hashlib.sha256(d.encode()).hexdigest()[:16]
    known = hh in hs or d in grtxt
    out.append((known,d,len(pages),sorted(pages)))
for k,d,n,pg in sorted(out):
    print('KNOWN' if k else 'NEW  ',d,n,','.join(x.replace('-who-to-call','') for x in pg))
print(len(out), sum(1 for o in out if not o[0]))
