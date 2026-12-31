const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const list = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const b = await chromium.launch();
for (const it of list) { const pg = await b.newPage({ viewport: { width: it.w, height: it.h }, deviceScaleFactor: 1 });
  await pg.goto('file://' + it.html); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
  const r = await pg.evaluate(({ w, h }) => { const root = document.body.firstElementChild; const bad = [], inner = [];
    for (const e of root.querySelectorAll('*')) { const q = e.getBoundingClientRect(); if (!q.width || !q.height) continue;
      if (q.right > w - 78 && e.tagName !== 'DIV' || q.right > w + 1 || q.bottom > h + 1 || q.left < -1 || q.top < -1) bad.push(e.tagName + ':' + (e.textContent || '').trim().slice(0, 26) + ' r' + Math.round(q.right) + ' b' + Math.round(q.bottom));
      if (e.tagName === 'DIV' && (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2)) inner.push((e.textContent || '').trim().slice(0, 22) + ' sh' + e.scrollHeight + '/' + e.clientHeight + ' sw' + e.scrollWidth + '/' + e.clientWidth); }
    const kids = [...root.children], ov = []; for (let i = 1; i < kids.length; i++) { const a = kids[i - 1].getBoundingClientRect(), c = kids[i].getBoundingClientRect(); if (c.top < a.bottom - 1) ov.push(i + ':' + Math.round(a.bottom) + '>' + Math.round(c.top)); }
    const last = kids[kids.length - 1].getBoundingClientRect(); const spare = Math.round(kids.length > 1 ? last.top - kids[kids.length - 2].getBoundingClientRect().bottom : 0);
    return { bad, inner, ov, lastBottom: Math.round(last.bottom), spare, fonts: [...document.fonts].filter(f => f.status === 'loaded').length }; }, it);
  await pg.screenshot({ path: it.png }); const flag = (r.bad.length || r.inner.length || r.ov.length) ? 'CHECK ' : 'ok ';
  console.log(flag + it.name, 'spare', r.spare, 'lastBottom', r.lastBottom, 'fonts', r.fonts, r.bad.length ? JSON.stringify(r.bad).slice(0, 300) : '', r.inner.length ? JSON.stringify(r.inner).slice(0, 300) : '', r.ov.length ? JSON.stringify(r.ov) : ''); await pg.close(); }
await b.close(); })();
