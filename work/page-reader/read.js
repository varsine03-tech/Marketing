const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  fs.mkdirSync('/tmp/o', { recursive: true });
  const b = await chromium.launch(); const net = [];
  const urls = fs.readFileSync(__dirname + '/request.txt', 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
  let i = 0;
  for (const u of urls) {
    i++; const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    p.on('response', async r => { try { if ((r.headers()['content-type'] || '').includes('json') && r.url().includes('rearmenia')) net.push({ url: r.url(), status: r.status(), body: (await r.text()).slice(0, 60000) }); } catch (e) {} });
    let st = 'none'; try { const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); st = r && r.status(); } catch (e) { st = String(e); }
    await p.waitForTimeout(7000);
    for (let k = 0; k < 40; k++) { await p.mouse.wheel(0, 900); await p.waitForTimeout(250); }
    const d = await p.evaluate(() => ({ title: document.title, text: document.body.innerText, meta: [...document.querySelectorAll('meta')].map(m => [m.name || m.getAttribute('property'), m.content]), links: [...document.querySelectorAll('a,button')].map(a => [a.innerText.trim().slice(0, 80), a.href || '']), imgs: [...document.images].map(m => [m.alt, m.currentSrc, m.naturalWidth, m.naturalHeight]) })).catch(e => ({ error: String(e) }));
    fs.writeFileSync(`/tmp/o/${i}.json`, JSON.stringify({ u, st, final: p.url(), ...d }, null, 1));
    await p.screenshot({ path: `/tmp/o/${i}.jpg`, type: 'jpeg', quality: 70, fullPage: true }).catch(() => {});
    await p.close();
  }
  fs.writeFileSync('/tmp/o/net.json', JSON.stringify(net)); await b.close();
})();
