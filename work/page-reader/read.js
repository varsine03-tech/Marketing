const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  fs.mkdirSync('/tmp/o', { recursive: true });
  const b = await chromium.launch(); const log = [];
  const save = async (p, n) => { const d = await p.evaluate(() => ({ url: location.href, title: document.title, text: document.body.innerText, next: (document.getElementById('__NEXT_DATA__') || {}).textContent || '', links: [...document.querySelectorAll('a')].map(a => [a.innerText.trim().slice(0, 80), a.href]), imgs: [...document.images].map(m => [m.alt, m.currentSrc]) })); fs.writeFileSync(`/tmp/o/${n}.json`, JSON.stringify(d)); await p.screenshot({ path: `/tmp/o/${n}.jpg`, type: 'jpeg', quality: 70, fullPage: true }).catch(() => {}); };
  const mk = async t => { const p = await b.newPage({ viewport: { width: 1280, height: 900 } }); p.on('response', async r => { const u = r.url(); if (!/google|facebook|prismic|clarity|hotjar/.test(u) && !/\.(js|css|png|jpe?g|svg|woff2?|webp|ico)(\?|$)/.test(u) && !/yandex/.test(u)) { let x = ''; try { x = (await r.text()).slice(0, 40000); } catch (e) {} log.push({ t, u, s: r.status(), loc: r.headers()['location'], x }); } }); p.on('requestfailed', r => log.push({ t, fail: r.url().slice(0, 200), err: (r.failure() || {}).errorText })); p.on('console', m => m.type() === 'error' && log.push({ t, con: m.text().slice(0, 300) })); return p; };
  const scroll = async p => { for (let k = 0; k < 15; k++) { await p.mouse.wheel(0, 900); await p.waitForTimeout(200); } };
  const L = 'https://rearmenia.com/en/fundraisers';
  await Promise.all([
    (async () => { const p = await mk('click'); await p.goto(L, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); const a = p.locator('a[href*="fundraisers/actual-restart"]').first(); await a.click({ timeout: 10000 }).catch(e => log.push({ t: 'click', e: String(e) })); await p.waitForTimeout(7000); await scroll(p); await save(p, 'click'); })(),
    (async () => { const p = await mk('nav'); await p.goto(L, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); const r = await p.evaluate(() => { if (window.next && window.next.router) { window.next.router.push('/fundraisers/meetarte?tab=story'); return 'pushed'; } return 'no router'; }); log.push({ t: 'nav', r }); await p.waitForTimeout(8000); await scroll(p); await save(p, 'nav'); })(),
    (async () => { const p = await mk('direct'); await p.goto(L + '/meetarte', { waitUntil: 'domcontentloaded' }).catch(() => {}); await p.waitForTimeout(6000); await save(p, 'direct'); })(),
  ].map(x => x.catch(e => log.push({ e: String(e) }))));
  fs.writeFileSync('/tmp/o/log.json', JSON.stringify(log)); await b.close();
})();
