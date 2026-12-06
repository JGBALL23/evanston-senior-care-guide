// Facebook group lead-scan collector (supervising session, 5 Dec 2026).
// Use in his Chrome through javascript_tool, on https://www.facebook.com/groups/<id>/?sorting_setting=CHRONOLOGICAL
// 1) run this whole file once per page load (it answers 'ready');
// 2) then run:  await window.__escg.run(6)   twice (each call about 14 s; a call over 45 s fails).
// It returns counts and, for posts that pass the filter, the post id and the first 200 characters with links removed.
// Never copy a person's name from that text into a file or a message.
(()=>{
const careRe=/(assisted living|memory care|senior living|nursing home|skilled nursing|home care|caregiver|care giver|in-home care|dementia|alzheimer|elderly|aging (parent|mom|mother|dad|father)|ageing parent|senior (care|housing|apartment|community|communities|center|services)|independent living|retirement (home|community)|rehab (facility|center)|hospice|respite|long[- ]term care|elder ?care|adult day|companion care|power of attorney|medicaid|medicare|geriatric|my (mom|mother|dad|father|grandmother|grandma|grandfather|grandpa|parents) (is|are|has|have|needs|need|can no longer|fell|was))/i;
const askRe=/(\?|recommend|looking for|anyone (know|have|used|tried)|any (suggestions|advice|experience|recs)|need (help|advice|a |an |to find)|does anyone|suggestions|advice|\bISO\b|in search of|help (me|us)|where (can|do|should)|who (do|can|should)|how (do|can|should))/i;
const adRe=/(we (offer|provide|are hiring|specialize)|our (team|services|agency|caregivers|community|staff|office)|call (us|today|now)|contact us|free (consultation|assessment)|now hiring|open house|schedule a tour|visit our|licensed (and|&) insured|book (now|today)|\d+ ?% off|i am (a|an) (caregiver|cna|nurse)|available (for|to) (work|care)|years? of experience)/i;
const S=window.__escg={seen:new Map(),steps:0};
S.grab=()=>{
  const feed=document.querySelector('div[role="feed"]'); if(!feed) return;
  for(const el of feed.children){
    if(el.__escgDone) continue;
    const msgEl=el.querySelector('[data-ad-comet-preview="message"],[data-ad-preview="message"],[data-ad-rendering-role="story_message"]');
    let txt=msgEl?msgEl.textContent:'';
    if(!txt){ let best=''; el.querySelectorAll('div[dir="auto"]').forEach(d=>{const t=d.textContent||''; if(t.length>best.length) best=t;}); txt=best; }
    txt=(txt||'').replace(/\s+/g,' ').trim();
    if(txt.length<15) continue;
    el.__escgDone=true;
    let pid='';
    const a=el.querySelector('a[href*="/posts/"],a[href*="/permalink/"]');
    if(a){ const m=(a.getAttribute('href')||'').match(/(?:posts|permalink)\/(\d+)/); if(m) pid=m[1]; }
    const key=pid||txt.slice(0,80);
    if(S.seen.has(key)) continue;
    const head=((el.querySelector('h2,h3,h4')||{}).textContent||'');
    S.seen.set(key,{pid,txt,own:/Joseph Gonzales/.test(head)});
  }
};
S.run=async(n)=>{
  for(let i=0;i<n;i++){ S.grab(); window.scrollTo(0,document.body.scrollHeight); await new Promise(r=>setTimeout(r,2200)); S.steps++; }
  S.grab();
  const all=[...S.seen.values()];
  const care=all.filter(p=>careRe.test(p.txt));
  const hits=care.filter(p=>askRe.test(p.txt)&&!adRe.test(p.txt)&&!p.own);
  const clean=s=>s.replace(/https?:\S+/g,'[link]').replace(/[=;&]/g,' ').slice(0,200);
  S.hits=hits;
  return JSON.stringify({g:(location.pathname.split('/')[2]||''),feed:!!document.querySelector('div[role="feed"]'),steps:S.steps,posts:all.length,withId:all.filter(p=>p.pid).length,care:care.length,ads:care.filter(p=>adRe.test(p.txt)).length,own:all.filter(p=>p.own).length,hits:hits.slice(0,3).map(p=>({id:p.pid,s:clean(p.txt)}))});
};
return 'ready';
})()
