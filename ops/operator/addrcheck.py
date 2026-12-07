import json,re,html,subprocess,sys
E={e['tag']:e for e in json.load(open('/tmp/r2/batch2.json'))}
tags=sys.argv[1].split(',')
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
def fetch(u):
    r=subprocess.run(['curl','-sS','-L','--max-time','25','-A',UA,'-w','\n%{http_code}',u],capture_output=True,text=True,errors='replace')
    out=r.stdout; code=out.rsplit('\n',1)[-1] if out else '000'; return code,out.rsplit('\n',1)[0] if out else ''
def cfdecode(h):
    try:
        r=int(h[:2],16); return ''.join(chr(int(h[i:i+2],16)^r) for i in range(2,len(h),2))
    except Exception: return ''
res={}
for t in tags:
    e=E[t]; addr=e['to'].lower(); base=e['page'].rstrip('/')
    found=None; codes=[]
    for u in [base+'/', base+'/contact', base+'/contact-us', base+'/contact/', base+'/contact-us/', base+'/about', base+'/about-us']:
        code,s=fetch(u); codes.append(code)
        txt=(html.unescape(s)+' '+' '.join(cfdecode(m) for m in re.findall(r'data-cfemail="([0-9a-f]+)"',s))).lower()
        txt2=txt.replace('%40','@').replace('[at]','@').replace(' at ','@')
        if addr in txt or addr in txt2:
            found=u; break
    res[t]={'to':e['to'],'found_on':found,'codes':codes}
    print(t,e['to'],'->',found or ('NOT FOUND '+','.join(codes)),flush=True)
json.dump(res,open('/tmp/r2/addr_'+tags[0]+'.json','w'),indent=1)
