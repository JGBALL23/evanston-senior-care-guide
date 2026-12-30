#!/usr/bin/env node
/* Survey rows: the data files against the State's lookup, place by place (ESCG worker, task ACQ-2050, 30 Dec 2026).

WHY. The release check of the town record pages (#591, 29 Dec 2026) passed while Lincolnwood Place was one survey row
short (exit 29 August 2026, a facility-reported incident, "View 2567/POC"); a third reading found it. Run this before
any release check of record pages: it compares every survey since 1 January 2025, by count and row by row.

WHAT IT READS. The State's facility lookup, https://llcs.dph.illinois.gov/s/facility-lookup (a Salesforce site; its
elements sit in open shadow roots, which Playwright's selectors pierce). For each place of the data files:
  1. type the record name (record_name) into the Facility Name box (input id facilityNameInput-11); after a few seconds
     a list of options ([role=option]) appears. Pressing Search with a part of a name answers "No Results!", so the
     option is clicked instead; clicking one opens that entry in place.
  2. a name can have several entries (the list shows each option twice; an earlier holder's entry can carry the same
     Facility ID, so entries are told apart by their surveys): the nursing home of the same community (Facility Type "Long Term Care Facility")
     and an earlier license holder's entry. Every entry with that exact name is opened; only those whose Facility Type
     is "Assisted Living/Shared Housing Establishment" are read. An earlier holder's surveys belong to the place's page
     too (its page lists the visits made before the current license), so the rows of all such entries are joined,
     a row that is the same in two entries counts once; two different rows under one Survey ID both count.
  3. the Surveys tab lists per survey: Survey ID #, Survey Exit Date, Survey Type (a survey with two types lists both,
     one per line, e.g. "Annual Lic. Only = ..." and "7D FRI = ..."), and a link "View 2567" (the State's report) or
     "View 2567/POC" (report and the place's plan of correction), or no link.
COMPARED with each data visit {ended, why[], posted[]}: the exit date; the types (annual: "Annual"; complaint: "COI" or
"Complaint"; incident: "FRI" or "Facility Reported"; special: "Special"; desk: "Desk"; anything else is printed as
unknown); posted (report for 2567; for 2567/POC report and plan, or the plan alone: the link's name does not
say which, so a data row with the plan alone is printed as CHECK, to be opened by hand).

USE. node -e is not needed; from any directory:
   node ops/tools/survey_compare.js SITE_DIR [--only SLUG,SLUG] [--json OUT]
SITE_DIR is a clone of main or of a record-pages branch; it reads data/evanston-records.json, data/town-records.json
(places, and held[].record when present). Reads only; writes nothing but OUT. Exit 0: every place agrees; 1: at least
one difference (printed); 2: a place could not be read (printed; read it by hand).
*/
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const LOOKUP = 'https://llcs.dph.illinois.gov/s/facility-lookup';
const AL = 'Assisted Living/Shared Housing Establishment';
const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
const args = process.argv.slice(2);
const site = args[0];
if (!site) { console.error('usage: survey_compare.js SITE_DIR [--only a,b] [--json OUT]'); process.exit(2); }
const only = args.includes('--only') ? args[args.indexOf('--only') + 1].split(',') : null;
const out = args.includes('--json') ? args[args.indexOf('--json') + 1] : null;

function places() {
  const list = [];
  for (const f of ['data/evanston-records.json', 'data/town-records.json']) {
    const p = path.join(site, f);
    if (!fs.existsSync(p)) continue;
    const d = JSON.parse(fs.readFileSync(p, 'utf8'));
    for (const x of d.places || []) list.push({ ...x, file: f, since: d.visits_from });
    for (const h of d.held || []) if (h.record) list.push({ ...h.record, file: f + ' (held)', since: d.visits_from });
  }
  return list.filter(x => !only || only.includes(x.slug));
}
const toIso = s => { const m = s.match(/^(\d+) (\w+) (\d{4})$/); return m ? `${m[3]}-${String(MONTHS.indexOf(m[2]) + 1).padStart(2, '0')}-${m[1].padStart(2, '0')}` : s; };
const usIso = s => { const m = s.match(/(\d\d)\/(\d\d)\/(\d{4})/); return m ? `${m[3]}-${m[1]}-${m[2]}` : s; };
function kinds(t) {
  const k = [];
  for (const line of t.split('\n').map(s => s.trim()).filter(Boolean)) {
    if (/Annual/i.test(line)) k.push('annual');
    else if (/COI|Complaint/i.test(line)) k.push('complaint');
    else if (/FRI|Facility Reported/i.test(line)) k.push('incident');
    else if (/Special/i.test(line)) k.push('special');
    else if (/Desk/i.test(line)) k.push('desk');
    else k.push('unknown:' + line);
  }
  return [...new Set(k)].sort();   /* a type the list prints twice for one survey counts once */
}

async function openEntry(b, name, idx) {
  const p = await b.newPage();
  await p.goto(LOOKUP, { waitUntil: 'networkidle', timeout: 90000 });
  await p.waitForTimeout(2500);
  await p.fill('#facilityNameInput-11', name);
  await p.waitForTimeout(4000);
  const opts = p.locator('[role=option]').filter({ hasText: new RegExp('^\\s*' + name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*$', 'i') });
  const n = await opts.count();
  if (idx >= n) { await p.close(); return { n }; }
  await opts.nth(idx).click();
  await p.waitForTimeout(6000);
  const body = await p.locator('body').innerText();
  const type = (body.match(/Facility Type\n([^\n]+)/) || [])[1] || '';
  const id = (body.match(/Facility ID\n([^\n]+)/) || [])[1] || '';
  let rows = [];
  if (type.trim() === AL) {
    await p.getByRole('tab', { name: 'Surveys' }).click();
    await p.waitForTimeout(4500);
    const txt = (await p.locator('[role=tabpanel]:visible').allInnerTexts()).join('\n');
    for (const blk of txt.split(/Survey ID #/).slice(1)) {
      const sid = (blk.match(/^\s*([^\n]+)/) || [])[1];
      const exit = usIso(((blk.match(/Survey Exit Date\s*\n\s*([^\n]+)/) || [])[1] || '').trim());
      const after = blk.split(/Survey Type/)[1] || ''; const tpart = after.indexOf('View 2567') >= 0 ? after.slice(0, after.indexOf('View 2567')) : after;
      const posted = /View 2567\/POC/.test(blk) ? ['plan', 'report'] : /View 2567/.test(blk) ? ['report'] : [];
      rows.push({ id: sid && sid.trim(), exit, why: kinds(tpart), posted });
    }
  }
  await p.close();
  return { n, type: type.trim(), id: id.trim(), rows };
}

(async () => {
  const b = await chromium.launch();
  const report = []; let diff = false, fail = false;
  for (const pl of places()) {
    const name = pl.record_name;
    const r = { slug: pl.slug, file: pl.file, record_name: name, entries: [], problems: [] };
    try {
      let idx = 0, n = 1; const seen = new Set(), rows = new Map();
      while (idx < n && idx < 12) {
        const e = await openEntry(b, name, idx); n = e.n; idx++;
        const sig = e.id + '|' + e.type + '|' + JSON.stringify(e.rows || []); if (!e.type || seen.has(sig)) continue; seen.add(sig);
        r.entries.push({ facility_id: e.id, type: e.type, surveys: e.rows.length });
        for (const [i, x] of e.rows.entries()) rows.set([x.id, x.exit, x.why.join('+'), x.posted.join('+'), e.rows.slice(0, i).filter((y) => JSON.stringify(y) === JSON.stringify(x)).length].join('|'), x);  /* the list can print one Survey ID twice, once without a type (Arbor Terrace Highland Park, 18 Feb 2026): both rows count, as the page shows both; identical entries of one name count once */
      }
      if (!r.entries.some(e => e.type === AL)) throw new Error('no entry of type ' + AL + ' under ' + name);
      const since = toIso(pl.since || '1 January 2025');
      const state = [...rows.values()].filter(x => x.exit >= since).sort((a, b) => b.exit.localeCompare(a.exit));
      const data = (pl.visits || []).map(v => ({ exit: toIso(v.ended), why: [...(v.why || [])].sort(), posted: [...(v.posted || [])].sort() }));
      r.state_count = state.length; r.data_count = data.length;
      if (state.length !== data.length) r.problems.push(`count: State ${state.length}, data ${data.length}`);
      const used = new Set();
      for (const s of state) {
        const j = data.findIndex((d, k) => !used.has(k) && d.exit === s.exit && JSON.stringify(d.why) === JSON.stringify(s.why.filter(w => !w.startsWith('unknown'))) );
        const k = j >= 0 ? j : data.findIndex((d, k) => !used.has(k) && d.exit === s.exit);
        if (k < 0) { r.problems.push(`State row missing in data: ${s.exit} ${s.why.join('+')} posted ${s.posted.join('+') || 'none'} (${s.id})`); continue; }
        used.add(k); const d = data[k];
        if (JSON.stringify(d.why) !== JSON.stringify(s.why)) r.problems.push(`${s.exit}: type State ${s.why.join('+') || 'blank'}, data ${d.why.join('+') || 'blank'}`);
        if (JSON.stringify(d.posted) !== JSON.stringify(s.posted)) {
          /* "View 2567/POC" can open the place's plan alone (Lincolnwood Place, 29 Aug 2026: a 2-page plan, read 30 Dec 2026) or
             the State's statement with the plan filled in (Northbrook Inn, 1 May 2026): the link's name does not say which. */
          const open = JSON.stringify(s.posted) === '["plan","report"]' && JSON.stringify(d.posted) === '["plan"]';
          r.problems.push(open ? `${s.exit}: CHECK the document behind "View 2567/POC": data says the plan alone; open it to see whether the State's report is in it`
            : `${s.exit}: posted State ${s.posted.join('+') || 'none'}, data ${d.posted.join('+') || 'none'}`);
        }
      }
      data.forEach((d, k) => { if (!used.has(k)) r.problems.push(`data row not on the State's list: ${d.exit} ${d.why.join('+')}`); });
      if (r.problems.length) diff = true;
    } catch (e) { r.problems.push('NOT READ: ' + String(e && e.stack || e).split('\n').slice(0,3).join(' | ')); fail = true; }
    report.push(r);
    console.log(`${r.problems.length ? 'DIFF' : 'SAME'}  ${r.slug}  State ${r.state_count ?? '?'} / data ${r.data_count ?? '?'}  entries ${r.entries.map(e => e.facility_id + ' ' + (e.type === AL ? 'AL' : e.type)).join(', ')}`);
    for (const p of r.problems) console.log('      ' + p);
  }
  await b.close();
  const summary = { read_utc: new Date().toISOString().slice(0, 16) + 'Z', places: report.length, same: report.filter(r => !r.problems.length).length, report };
  if (out) fs.writeFileSync(out, JSON.stringify(summary, null, 1) + '\n');
  console.log(`${summary.same} of ${summary.places} agree`);
  process.exit(fail ? 2 : diff ? 1 : 0);
})();
