#!/usr/bin/env python3
"""Tests of ops/loopctl.py v4.8, v4.8.1 and v4.8.2 on the actual state of 28 Nov 2026 08:39 UTC.

  sh prepare.sh /path/to/clone              # writes the state snapshots to /tmp/escg-v48 (or $ESCG_T)
  python3 run_tests.py /path/to/loopctl.py  # the helper under test; default: the helper of commit 6bed9709 (v4.8.2)

OLD is the helper as it stood at the 08:39Z close (v4.7.1): the tests first reproduce the fault with it.
"""
import json, os, shutil, subprocess, sys
T=os.environ.get('ESCG_T','/tmp/escg-v48')
NEW=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else T+'/head/ops/loopctl.py'
OLD=T+'/before/ops/loopctl.py'
RUN='cse_014eaiSatXS1q27vkUDbsXyD'
ok_all=True
def mk(name, src, helper=NEW, edit=None):
    dst=T+'/w/'+name
    shutil.rmtree(dst, ignore_errors=True); os.makedirs(dst+'/ops')
    for f in ('esc-tour-loop.json','cloud.json'): shutil.copy(src+'/ops/'+f, dst+'/ops/'+f)
    shutil.copy(helper, dst+'/ops/loopctl.py')
    if edit:
        p=dst+'/ops/esc-tour-loop.json'; d=json.load(open(p)); edit(d); open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
    return dst
def run(dst, *args):
    p=subprocess.run(['python3','ops/loopctl.py']+list(args), cwd=dst, capture_output=True, text=True)
    try: o=json.loads(p.stdout)
    except Exception: o={'_raw':(p.stdout+p.stderr)[:400]}
    return p.returncode, o
def state(dst): return json.load(open(dst+'/ops/esc-tour-loop.json'))
def check(label, cond, detail=''):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(('PASS ' if cond else 'FAIL ')+label+((' | '+detail) if detail else ''))
A=json.load(open(T+'/close_args.json'))
def close(dst, now, run_id=RUN, reason=None, extra=()):
    return run(dst,'close',run_id,'--done',str(A['done']),'--changed',str(A['changed']),'--outcome',A['outcome'],'--launch',A['launch'],'--tasks',A['tasks'] or '','--stop-reason',reason or A['stop_reason'],'--considered',A['considered'] or '','--resume-when',A['resume_when'] or '','--now',now,*extra)
LONG=("Sources read 28 Nov 2026: strategy quarter objectives, planner/projects, scoreboard daily rows 23-27 Nov, Search Console read of 25 Nov. "
      "Candidates compared: (a) outside listings on public resource pages, (b) local-intent pages for six towns, (c) a trust page. "
      "Chosen (a): three institutions publish resource lists with a published route for additions; first results do not wait for a merge. "
      "(b) needs town-level evidence that the 25 Nov read does not hold; (c) is already pull request 94.")
PJ={"name":"Outside listings on local resource pages","goal":"Get the guide listed on three public resource pages that Evanston families are sent to","metric":"listings live; referral visitors by referrer","why":"Strategy Q1-5 has no project; scoreboard 23-27 Nov shows no referral visitors; three institutions publish resource lists (pages read 28 Nov 2026)","plan":"investigate routes; strategy; prepare submissions for the operator; measure","next_step":"Read each institution's page for how additions are asked for and write research/listings-routes.md","kill_when":"No listing accepted within 6 weeks of three submissions"}
json.dump(PJ, open(T+'/pj.json','w'))
json.dump(dict(PJ,name="Outside listings on resource pages of local institutions"), open(T+'/pj_dup.json','w'))

print('=== A. FIX 1 on the actual state 72659f65 (before the 08:39Z close), same close arguments')
d0=mk('a_old',T+'/before',OLD)
rc,o=close(d0,'2026-11-28T08:39Z'); fb=state(d0)['planner']['fallback']
check('old helper reproduces the fault', o.get('next')=='no' and fb['last_conclusion']['rest_hours']==12 and fb['exhausted_until_utc']=='2026-11-28T20:39Z', 'tasks_added=%s rest_hours=%s exhausted_until=%s next=%s wake=%s'%(fb['last_conclusion']['tasks_added'],fb['last_conclusion']['rest_hours'],fb['exhausted_until_utc'],o.get('next'),o.get('wake_minutes')))
def off(d): d['planner'].setdefault('project_discovery',{})['enabled']=False
d1=mk('a_new_isolated',T+'/before',NEW,off)
rc,o=close(d1,'2026-11-28T08:39Z'); fb=state(d1)['planner']['fallback']
check('new helper, discovery assignment switched off to isolate the fix: no rest after productive discovery', rc==0 and fb['last_conclusion']['tasks_added']==2 and fb['last_conclusion']['rest_hours']==0 and not fb['exhausted_until_utc'] and o.get('next')=='yes', 'tasks_added=%s rest_hours=%s exhausted_until=%r next=%s next_work=%s'%(fb['last_conclusion']['tasks_added'],fb['last_conclusion']['rest_hours'],fb['exhausted_until_utc'],o.get('next'),o.get('next_work')))

print('=== B. FIX 2 on the same state: the session is assigned discovery instead of stopping')
d2=mk('b_new',T+'/before',NEW)
rc,s=run(d2,'status','--monitor-hours','12','--run',RUN,'--now','2026-11-28T08:39Z'); pd=s['project_discovery']
check('status: project discovery due while all five projects wait and no frontier question is open', pd['due'] and pd['starts_sessions'] and s['projects']['due']==[] and s['frontier']['open']==0, 'lens=%s lenses_due=%d eligible=%s'%(pd['lens']['id'],len(pd['lenses_due']),s['eligible']))
rc,o=close(d2,'2026-11-28T08:39Z')
check('close with no-worthwhile-work is refused (exit 6), nothing written', rc==6 and o.get('refused') and state(d2)['controller']['lock']['holder']==RUN, 'lens=%s | %s'%((o.get('lens') or {}).get('id'), (o.get('reason') or '')[:90]))
rc,o=run(d2,'start','discover:objectives','--now','2026-11-28T08:40Z')
rc,o=run(d2,'project-discover','objectives','--result','too short','--now','2026-11-28T08:55Z')
check('a discovery without sources is not accepted', rc==2, str(o)[:100])
rc,o=run(d2,'project-discover','objectives','--from',T+'/pj.json','--result',LONG,'--now','2026-11-28T08:55Z')
check('discovery recorded with a new project', rc==0 and o.get('project')=='PJ06' and o.get('minutes')==15, 'project=%s minutes=%s lenses_due_left=%s'%(o.get('project'),o.get('minutes'),o.get('lenses_due_left')))
rc,o=run(d2,'project-discover','intermediaries','--result',LONG,'--now','2026-11-28T08:56Z')
check('a second discovery in the same session is refused (exit 5)', rc==5, (o.get('reason') or '')[:80])
rc,o=close(d2,'2026-11-28T08:57Z')
check('close is refused while the new project has a due step (exit 6)', rc==6 and 'PJ06' in (o.get('reason') or ''), (o.get('reason') or '')[:70])
rc,o=run(d2,'start','project:PJ06','--now','2026-11-28T08:57Z')
rc,o=run(d2,'project-step','PJ06','--run',RUN,'--result','Routes read on three institutions pages 28 Nov 2026; research/listings-routes.md written; two submissions prepared for the operator in growth.json','--new-evidence','after package #91 merges, check the listings','--verdict','waiting','--resume-when','2026-12-05T15:00Z','--lane','execute','--now','2026-11-28T09:20Z')
check('waiting for the merge is still refused (exit 5)', rc==5, str(o)[:60])
rc,o=run(d2,'project-step','PJ06','--run',RUN,'--result','Routes read on three institutions pages 28 Nov 2026; research/listings-routes.md written; two submissions prepared for the operator in growth.json','--new-evidence','Measure: when the operator has sent both submissions, check each page weekly for the listing and the scoreboard for referral visitors','--verdict','waiting','--resume-when','2026-12-05T15:00Z','--lane','measure','--now','2026-11-28T09:20Z')
lk=state(d2)['controller']['lock']
base_min=json.load(open(T+'/before/ops/esc-tour-loop.json'))['controller']['lock'].get('productive_min') or 0
check('project step recorded; discovery (15 min) and step (23 min) count as productive time', rc==0 and lk.get('productive_min')==base_min+15+23, 'productive_min %s -> %s; new deliverables=%s'%(base_min,lk.get('productive_min'),lk.get('deliverables')[-2:]))
rc,o=close(d2,'2026-11-28T09:21Z'); st=state(d2); rec=st['controller']['sessions'][0]; fb=st['planner']['fallback']
check('close accepted; chain continues (next=yes) with the next lens; backlog discovery not rested', rc==0 and o.get('next')=='yes' and o.get('wake_minutes') is None and not fb.get('exhausted_until_utc') or False, 'next=%s next_work=%s'%(o.get('next'),o.get('next_work')))
check('session record says why the chain continues', rec.get('next')=='yes' and rec.get('project_discovery',{}).get('recorded')==[{'lens':'objectives','project':'PJ06'}] and any('project discovery' in w for w in rec.get('next_work',[])), 'recorded=%s lenses_left=%d'%(rec['project_discovery']['recorded'],len(rec['project_discovery']['lenses_due_left'])))
rc,v=run(d2,'validate'); check('validate ok', v.get('ok'), str(v.get('problems'))[:80])

print('=== C. The actual state AFTER the close (ba961bf4, carrying the wrong 12-hour rest) with the new helper')
d3=mk('c_after',T+'/after',NEW)
rc,s=run(d3,'status','--monitor-hours','12','--now','2026-11-28T08:40Z')
check('work is eligible at once instead of nothing until 17:28Z', s['work_now'] and s['eligible']>=2 and s['fallback']['due'] and s['project_discovery']['starts_sessions'], 'eligible=%s fallback due=%s resting_until=%s lens=%s'%(s['eligible'],s['fallback']['due'],s['fallback']['resting_until'],s['project_discovery']['lens']['id']))
rc,so=run(mk('c_after_old',T+'/after',OLD),'status','--monitor-hours','12','--now','2026-11-28T08:40Z')
same=all(so[k]==s[k] for k in ('ready','recheck_due','open_items','scouts_due','event_waits','monitor','plan','sweep','package','strategy','addenda','handoff_waiting')) and so['projects']==s['projects'] and so['frontier']==s['frontier']
check('everything else is unchanged against the old helper (ready, rechecks, waits, monitor, plan and lane saturation, sweeps, package, projects, frontier)', same, 'saturated lanes=%s projects due=%s event_waits=%d'%(s['plan']['saturated'],s['projects']['due'],len(s['event_waits'])))
st3=state(d3)
check('legitimate waits untouched: PJ01-PJ05 keep their dates; ACQ-213 waits until 8 Dec', [p.get('not_before_utc') for p in st3['planner']['projects']]==['2026-12-02T12:00Z','2026-12-01T15:00Z','2026-11-29T15:00Z','2026-12-02T12:00Z','2026-12-05T06:30Z'] and any(t['id']=='ACQ-213' and t['status']=='waiting_on_data' for t in st3['queue']), '')

print('=== D. Bounds: every lens once, then it stops; an empty conclusion still rests')
d4=mk('d_chain',T+'/after',NEW)
import datetime as dt
t=dt.datetime(2026,11,28,8,45); f=lambda x:x.strftime('%Y-%m-%dT%H:%MZ'); n=0; lenses=[]
while True:
    rc,s=run(d4,'status','--monitor-hours','12','--now',f(t)); pd=s['project_discovery']
    if not pd['starts_sessions']: break
    rid='cse_sim%02d'%n; run(d4,'lock',rid,'--now',f(t)); run(d4,'start','discover:'+pd['lens']['id'],'--now',f(t))
    t+=dt.timedelta(minutes=12)
    rc,o=run(d4,'project-discover',pd['lens']['id'],'--result',LONG.replace('Chosen (a)','None chosen: (a)'),'--now',f(t)); lenses.append(pd['lens']['id'])
    rc,o=close(d4,f(t+dt.timedelta(minutes=1)),rid); t+=dt.timedelta(minutes=4); n+=1
    if n>12: break
check('discovery ran once per lens and then stopped being eligible', n==8 and len(set(lenses))==8, 'sessions=%d lenses=%s'%(n,lenses))
rc,s=run(d4,'status','--monitor-hours','12','--now',f(t)); pd=s['project_discovery']
stt=state(d4)['planner']['project_discovery']['state']
check('after the last lens: nothing to discover until its evidence can have changed', not pd['starts_sessions'] and pd['lenses_due']==[] and len(stt)==8, 'lenses examined=%d; first one due again %s + 168 h; backlog discovery due=%s'%(len(stt),stt['objectives']['last_utc'],s['fallback']['due']))
rid='cse_simFB'; run(d4,'lock',rid,'--now',f(t))
rc,o=close(d4,f(t),rid)
check('with the lenses done, backlog discovery is asked for before a stop (exit 6)', rc==6 and 'avenue' in (o.get('reason') or ''), (o.get('reason') or '')[:60])
for i,(av,key) in enumerate((('needs','needs:test-a'),('search','search:test-b'),('channels','channels:test-c'))):
    run(d4,'start','explore:'+key,'--now',f(t)); t+=dt.timedelta(minutes=3)
    run(d4,'explore',key,'--avenue',av,'--candidates','1','--added','0','--result','test: sources read 28 Nov 2026; nothing passed the gate','--now',f(t))
rc,o=close(d4,f(t),rid); fb=state(d4)['planner']['fallback']
check('an EMPTY conclusion still rests (12 hours) and ends the chain', rc==0 and o.get('next')=='no' and fb['last_conclusion']['rest_hours']==12 and fb['last_conclusion']['tasks_added']==0, 'rest_hours=%s next=%s wake=%s next_work=%s'%(fb['last_conclusion']['rest_hours'],o.get('next'),o.get('wake_minutes'),o.get('next_work')))
rc,o=run(d4,'project-discover','objectives','--result',LONG,'--now',f(t))
check('a lens inside its cadence cannot be recorded again (exit 5 or no lock)', rc in (2,5), str(o)[:70])

print('=== E. Capacity: the usage reserve')
def tight(d): d['planner']['budget_hours_per_day']=2.9   # 2.2 h used in 24 h at 08:40Z = 76% of 2.9
d5=mk('e_room',T+'/after',NEW,tight)
rc,s=run(d5,'status','--monitor-hours','12','--now','2026-11-28T08:40Z'); pd=s['project_discovery']
check('reserve in its last quarter: no discovery of any kind is eligible', not pd['starts_sessions'] and 'usage reserve' in (pd['waiting_for'] or '') and not s['fallback']['due'] and s['eligible']==0, 'used=%s of %s h | waiting_for=%s'%(s['budget']['used_hours_24h'],s['budget']['limit_hours_per_day'],(pd['waiting_for'] or '')[:40]))
rm=[x for x in s['next_due'] if 'usage reserve' in x['what']]
check('the moment capacity frees up is among the due times (the monitoring pass at 17:28Z still comes first)', bool(rm) and s.get('wake_utc')=='2026-11-28T17:28Z', 'room again at %s; wake_utc=%s'%(rm[0]['utc'] if rm else None, s.get('wake_utc')))
U=s['budget']['used_minutes_24h']
def nomon(d):   # exactly at three quarters, and nothing else due before the evening: room returns when the oldest session starts to roll off
    d['planner']['budget_hours_per_day']=U/45.0; d['controller']['monitor']['last_utc']='2026-11-28T08:30Z'
    for a_ in d['planner'].get('angles') or []: a_['next_check_utc']='2026-11-29T12:00Z'
    for l_ in d['planner'].get('lanes') or []: l_['cooldown_until_utc']='2026-11-29T12:00Z'
d5b=mk('e_room2',T+'/after',NEW,nomon)
rc,sb=run(d5b,'status','--monitor-hours','12','--now','2026-11-28T08:40Z'); rmb=[x for x in sb['next_due'] if 'usage reserve' in x['what']]
check('with nothing else due sooner, the wake IS the moment capacity frees up', bool(rmb) and sb.get('wake_utc')==rmb[0]['utc'], 'used %s min in 24 h; room again %s; wake_utc=%s'%(U, rmb[0]['utc'] if rmb else None, sb.get('wake_utc')))
rc,s2=run(d5,'status','--monitor-hours','12','--now',rm[0]['utc'])
check('at that moment discovery is eligible again', s2['project_discovery']['starts_sessions'] and s2['work_now'], 'used=%s h'%s2['budget']['used_hours_24h'])
def over(d): d['planner']['budget_hours_per_day']=2.0
d6=mk('e_over',T+'/before',NEW,over)
rc,o=close(d6,'2026-11-28T08:39Z')
check('reserve reached at close: the session may stop and the chain ends (next=no) with a resume time', rc==0 and o.get('next')=='no' and o['budget']['over'] and o.get('wake_minutes'), 'used=%s of 2.0 h next=%s wake=%s discovery_room=%s'%(o['budget']['used_hours_24h'],o.get('next'),o.get('wake_minutes'),o.get('discovery_room')))
def near(d): d['planner']['budget_hours_per_day']=2.6   # 1.75 h before the session = 67% of 2.6; 2.2 h with it = 85%
d7=mk('e_closing',T+'/before',NEW,near)
rc,s=run(d7,'status','--monitor-hours','12','--run',RUN,'--now','2026-11-28T08:39Z')
rc,o=close(d7,'2026-11-28T08:39Z')
check('the closing session counts at once: room before it, none after it, so no chain is started into a used-up reserve', s['project_discovery']['waiting_for'] is None and rc==0 and o.get('next')=='no' and o.get('discovery_room') is False, 'status before close: discovery due=%s | close: next=%s wake=%s wake_utc=%s'%(s['project_discovery']['due'],o.get('next'),o.get('wake_minutes'),o.get('wake_utc')))

print('=== F. Order and switches')
d8=mk('f_projects',T+'/src/7c7a8ef',NEW)
rc,s=run(d8,'status','--monitor-hours','12','--now','2026-11-28T00:08Z'); pd=s['project_discovery']
check('project steps due: discovery waits (development before discovery)', [p['id'] for p in s['projects']['due']]==['PJ01','PJ02','PJ03','PJ04'] and not pd['starts_sessions'] and 'project step' in (pd['waiting_for'] or ''), pd['waiting_for'] or '')
d9=mk('f_frontier',T+'/src/e54ef92',NEW)
rc,s=run(d9,'status','--monitor-hours','12','--now','2026-11-27T19:55Z'); pd=s['project_discovery']
check('open frontier questions: they come first', s['frontier']['starts_sessions'] and not pd['starts_sessions'] and 'frontier' in (pd['waiting_for'] or ''), 'open=%s'%s['frontier']['open'])
run(d9,'lock','cse_t','--now','2026-11-27T19:56Z'); rc,o=close(d9,'2026-11-27T19:58Z','cse_t')
check('frontier gate unchanged (exit 6)', rc==6 and 'frontier' in (o.get('reason') or ''), '')
d10=mk('f_recut',T+'/src/c3ba2046',NEW)
run(d10,'lock','cse_t','--now','2026-11-27T07:10Z'); rc,o=close(d10,'2026-11-27T07:12Z','cse_t','time')
check('second-cut gate unchanged (exit 6)', rc==6 and 'cut' in (o.get('reason') or ''), '')
def poff(d): d['planner']['projects_enabled']=False
rc,s=run(mk('f_off',T+'/after',NEW,poff),'status','--monitor-hours','12','--now','2026-11-28T08:40Z')
check('switch: planner/projects_enabled false turns the assignment off', not s['project_discovery']['enabled'] and not s['project_discovery']['starts_sessions'], '')
def ploff(d): d['planner']['enabled']=False
rc,s=run(mk('f_off2',T+'/after',NEW,ploff),'status','--monitor-hours','12','--now','2026-11-28T08:40Z')
check('switch: planner/enabled false turns all discovery off', not s['project_discovery']['starts_sessions'] and not s['fallback']['due'], 'eligible=%s'%s['eligible'])

print('=== G. Duplicates and a failed project')
d11=mk('g_dup',T+'/after',NEW)
run(d11,'lock','cse_a','--now','2026-11-28T08:45Z'); rc,o=run(d11,'project-discover','objectives','--from',T+'/pj.json','--result',LONG,'--now','2026-11-28T09:00Z')
run(d11,'project-step','PJ06','--run','cse_a','--result','x'*60,'--new-evidence','Measure listings weekly','--verdict','waiting','--resume-when','2026-12-05T15:00Z','--lane','measure','--now','2026-11-28T09:05Z')
close(d11,'2026-11-28T09:06Z','cse_a')
run(d11,'lock','cse_b','--now','2026-11-28T09:10Z'); rc,o=run(d11,'project-discover','intermediaries','--from',T+'/pj_dup.json','--result',LONG,'--now','2026-11-28T09:20Z')
check('a project that repeats a live one is refused (exit 5)', rc==5 and 'PJ06' in (o.get('reason') or ''), (o.get('reason') or '')[:60])
st=state(d11); st['planner']['project_discovery']['state'].update({l:{'last_utc':'2026-11-28T09:00Z'} for l in ('intermediaries','search-demand','local-intent','visitors','calendar','assets','benchmarks')}); open(d11+'/ops/esc-tour-loop.json','w').write(json.dumps(st,indent=1,ensure_ascii=False)+'\n')
rc,s=run(d11,'status','--monitor-hours','12','--now','2026-11-28T09:30Z'); before=s['project_discovery']['lenses_due']
rc,o=run(d11,'project-step','PJ06','--run','cse_b','--result','Failed: all three institutions answered that their lists hold only licensed providers and public agencies (pages and replies read 12 Dec 2026); an independent guide does not qualify under their published criteria; no other route exists for this class. Evidence: the three criteria pages.','--verdict','failed','--now','2026-11-28T09:31Z')
rc,s=run(d11,'status','--monitor-hours','12','--run','cse_c','--now','2026-11-28T09:32Z')
check('a failed project reopens discovery for its replacement', before==[] and rc==0 and len(s['project_discovery']['lenses_due'])==1 and s['project_discovery']['replaces_failed']=='PJ06', 'lenses_due before=%s after=%s'%(before,s['project_discovery']['lenses_due']))
print('ALL PASS' if ok_all else 'SOME FAILED')

print('=== H. New evidence reopens a lens before its cadence')
d12=mk('h_marker',T+'/after',NEW)
run(d12,'lock','cse_m','--now','2026-11-28T08:45Z')
for l in ('objectives','intermediaries'):
    st=state(d12); st['planner'].setdefault('project_discovery',{}).setdefault('state',{})[l]={'last_utc':'2026-11-28T08:44Z'}; open(d12+'/ops/esc-tour-loop.json','w').write(json.dumps(st,indent=1,ensure_ascii=False)+'\n')
rc,o=run(d12,'project-discover','search-demand','--result',LONG,'--now','2026-11-28T09:00Z')
mk_=state(d12)['planner']['project_discovery']['state']['search-demand'].get('marker')
close(d12,'2026-11-28T09:01Z','cse_m')
rc,s=run(d12,'status','--monitor-hours','12','--now','2026-12-02T21:00Z'); before='search-demand' in s['project_discovery']['lenses_due']
cl=json.load(open(d12+'/ops/cloud.json')); cl['scoreboard']['search_console'].append({'read_utc':'2026-12-02T20:05Z','period':'2026-11-02..2026-11-29','impressions':2000,'clicks':5,'average_position':30.1,'source':'make'}); open(d12+'/ops/cloud.json','w').write(json.dumps(cl,indent=1,ensure_ascii=False)+'\n')
rc,s=run(d12,'status','--monitor-hours','12','--now','2026-12-02T21:00Z')
check('the search lens is due again as soon as a newer Search Console read is recorded (4 days in, cadence 7)', rc==0 and mk_ and not before and 'search-demand' in s['project_discovery']['lenses_due'], 'examined read=%s; due before the new read=%s, after=%s'%(mk_,before,'search-demand' in s['project_discovery']['lenses_due']))
print('ALL PASS (with H)' if ok_all else 'SOME FAILED (with H)')

print('=== I. v4.8.1: the record keeps what the worker wrote')
h=mk('h_rec',T+'/after',NEW)
rc,s=run(h,'status','--monitor-hours','12','--now','2026-11-28T08:45Z'); pd=s['project_discovery']
check('method text asks for a result file, dates only', '--result-file' in pd['how'] and 'no clock times' in pd['how'] and '--result \\"' not in pd['how'], pd['how'][-240:-150])
run(h,'lock','cse_h1','--now','2026-11-28T08:45Z'); run(h,'start','discover:'+pd['lens']['id'],'--now','2026-11-28T08:45Z')
BAD1=LONG.replace('Chosen (a)','None chosen: (a)')+' A one-page printable (Medicare /bin/bash answer) was the third candidate.'
rc,o=run(h,'project-discover',pd['lens']['id'],'--result',BAD1,'--now','2026-11-28T08:57Z')
check('a result the shell rewrote ($0 -> /bin/bash) is refused, nothing recorded', rc==5 and 'result-file' in (o.get('error') or '') and not state(h)['planner'].get('project_discovery',{}).get('log'), str(o)[:90])
BAD2=LONG.replace('Chosen (a)','None chosen: (a)')+' Directories disagree: about ,300 to ,900 a month.'
rc,o=run(h,'project-discover',pd['lens']['id'],'--result',BAD2,'--now','2026-11-28T08:57Z')
check('a result with a lost dollar figure ($2,300 -> ,300) is refused', rc==5 and not state(h)['planner'].get('project_discovery',{}).get('log'), str(o)[:70])
TXT=LONG.replace('Chosen (a)','None chosen: (a)')+' Figures as the source shows them: $0 premium plans; $2,300 to $5,900 a month; $5.50 a day; `backticks` and "quotes" stay. '+('Further candidate detail with its source and date. '*52)+'LAST-WORD-OF-THE-RESULT.'
open(h+'/result.txt','w').write(TXT)
rc,o=run(h,'project-discover',pd['lens']['id'],'--result-file','result.txt','--now','2026-11-28T08:57Z')
e=(state(h)['planner']['project_discovery']['log'] or [{}])[0]
check('the same text from a file is recorded whole (%d characters, dollar figures intact)'%len(TXT), rc==0 and e.get('result','').endswith('LAST-WORD-OF-THE-RESULT.') and '$0 premium' in e['result'] and '$2,300 to $5,900' in e['result'] and '$5.50' in e['result'] and len(e['result'])>3000, 'kept=%d of %d'%(len(e.get('result','')),len(' '.join(TXT.split()))))
check('nothing else in the entry changed', e.get('lens')==pd['lens']['id'] and e.get('run')=='cse_h1' and e.get('utc')=='2026-11-28T08:57Z' and e.get('project') is None, str({k:e.get(k) for k in ('utc','run','lens','project')}))
rc,o=run(h,'project-discover','intermediaries','--result-file','missing.txt','--now','2026-11-28T08:58Z')
check('a missing result file is an error, not an empty record', rc==2 and 'cannot read' in (o.get('error') or ''), str(o)[:60])
h2=mk('h_step',T+'/after',NEW)
run(h2,'lock','cse_h2','--now','2026-12-02T12:05Z'); run(h2,'start','project:PJ01','--now','2026-12-02T12:05Z')
STEP='Search Console read 2 Dec 2026 through Make: the Medicare guide holds 912 impressions at position 9.1 against 781 at 11.4 on 25 Nov; 3 clicks. '+('Detail of the measurement with its source. '*70)+'END-OF-STEP.'
open(h2+'/step.txt','w').write(STEP)
rc,o=run(h2,'project-step','PJ01','--run','cse_h2','--result-file','step.txt','--new-evidence','Measure again after the next weekly read','--resume-when','2026-12-09T12:00Z','--verdict','waiting','--lane','measure','--now','2026-12-02T12:20Z')
lg=[p for p in state(h2)['planner']['projects'] if p['id']=='PJ01'][0]['log'][-1]
check('project-step takes the file too and keeps the step whole', rc==0 and lg['result'].endswith('END-OF-STEP.') and len(lg['result'])>3000, 'rc=%s kept=%d'%(rc,len(lg.get('result',''))))
rc,o=run(h2,'explore','needs:test-z','--avenue','needs','--added','0','--result','Read 2 Dec 2026: three public threads on respite, each already answered by the live guide; position 7.2 and 8.5 unchanged; none qualifies.','--candidates','3','--now','2026-12-02T12:25Z')
check('an ordinary short --result (positions 7.2, 8.5) is still accepted on the command line', rc==0, str(o)[:80])
rc,v=run(h,'validate'); rc2,v2=run(h2,'validate'); check('validate ok on both', v.get('ok') and v2.get('ok'), str(v.get('problems'))[:60])
print('=== J. v4.8.2: after an empty lens the same session may take the next one; a project found ends its discovery')
j=mk('j_cont',T+'/after',NEW)
open(j+'/r.txt','w').write(LONG.replace('Chosen (a)','None chosen: (a)'))
rc,s=run(j,'status','--monitor-hours','12','--now','2026-11-28T08:45Z'); l1=s['project_discovery']['lens']['id']
run(j,'lock','cse_j1','--now','2026-11-28T08:45Z'); run(j,'start','discover:'+l1,'--now','2026-11-28T08:45Z')
rc,o=run(j,'project-discover',l1,'--result-file','r.txt','--now','2026-11-28T08:52Z')
rc2,s=run(j,'status','--run','cse_j1','--monitor-hours','12','--now','2026-11-28T08:53Z'); pd=s['project_discovery']
check('after an empty lens nothing forces the session on (due false) and it may take the next lens', rc==0 and o.get('ok') and pd['due'] is False and pd.get('may_continue') is True and bool(pd['lens']) and pd['lens']['id']!=l1 and bool(pd['how']) and l1 not in pd['lenses_due'], 'due=%s may_continue=%s next lens=%s hint=%s'%(pd['due'],pd.get('may_continue'),(pd['lens'] or {}).get('id'),str(o.get('now'))[:60]))
if not pd.get('may_continue'):
    print('(the other checks of section J need v4.8.2 or later)')
else:
    l2=pd['lens']['id']; run(j,'start','discover:'+l2,'--now','2026-11-28T08:53Z')
    rc,o=run(j,'project-discover',l2,'--result-file','r.txt','--now','2026-11-28T09:04Z')
    mine=[e for e in state(j)['planner']['project_discovery']['log'] if e['run']=='cse_j1']
    check('a second empty lens in the same session is accepted', rc==0 and o.get('ok') and o.get('project') is None and len(mine)==2, 'rc=%s recorded by this session=%d'%(rc,len(mine)))
    rc,o=run(j,'project-discover',l1,'--result-file','r.txt','--now','2026-11-28T09:05Z')
    check('a lens already examined is still refused (exit 5, cadence)', rc==5 and 'cadence' in (o.get('reason') or ''), (o.get('reason') or '')[:70])
    rc,s=run(j,'status','--run','cse_j1','--monitor-hours','12','--now','2026-11-28T09:05Z'); l3=s['project_discovery']['lens']['id']
    run(j,'start','discover:'+l3,'--now','2026-11-28T09:05Z')
    rc,o=run(j,'project-discover',l3,'--from',T+'/pj.json','--result-file','r.txt','--now','2026-11-28T09:20Z'); pid=o.get('project')
    check('the third lens finds a project', rc==0 and bool(pid), 'lens=%s project=%s'%(l3,pid))
    rc,s=run(j,'status','--run','cse_j1','--monitor-hours','12','--now','2026-11-28T09:21Z'); pd=s['project_discovery']
    l4=pd['lenses_due'][0]
    rc,o=run(j,'project-discover',l4,'--result-file','r.txt','--now','2026-11-28T09:22Z')
    check('once a project is found the session cannot go on discovering (exit 5): it develops the project', rc==5 and str(pid) in (o.get('reason') or '') and pd.get('may_continue') is False and pd.get('found_here')==pid and pd['due'] is False, 'found_here=%s may_continue=%s | %s'%(pd.get('found_here'),pd.get('may_continue'),(o.get('reason') or '')[:50]))
    rc,o=close(j,'2026-11-28T09:23Z','cse_j1')
    check('and it cannot stop before the project it found has its first step (exit 6)', rc==6, str(o.get('reason') or o)[:70])
    run(j,'start','project:'+str(pid),'--now','2026-11-28T09:23Z')
    open(j+'/s.txt','w').write('Routes read on three institutions pages 28 Nov 2026; research/listings-routes.md written; two submissions prepared for the operator in growth.json')
    rc,o=run(j,'project-step',str(pid),'--run','cse_j1','--result-file','s.txt','--new-evidence','Check the three pages for the listing','--resume-when','2026-12-05T12:00Z','--verdict','waiting','--lane','measure','--now','2026-11-28T09:40Z')
    rc2,o2=close(j,'2026-11-28T09:41Z','cse_j1'); rec=state(j)['controller']['sessions'][0]
    check('close accepted; three discoveries in one session record; the chain goes on with the five lenses left', rc==0 and rc2==0 and o2.get('next')=='yes' and len(rec['project_discovery']['recorded'])==3 and len(rec['project_discovery']['lenses_due_left'])==5, 'step rc=%s close rc=%s next=%s recorded=%s left=%s'%(rc,rc2,o2.get('next'),rec['project_discovery']['recorded'],rec['project_discovery']['lenses_due_left']))
    rc,v=run(j,'validate'); check('validate ok', v.get('ok'), str(v.get('problems'))[:60])
print('ALL PASS' if ok_all else 'SOME FAILED')
