import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadPlaywright, findBrowser } from './lib.mjs';
const HERE = path.dirname(fileURLToPath(import.meta.url));
if (!process.env.PLAYWRIGHT_BROWSERS_PATH && fs.existsSync(path.join(HERE, '.pw-browsers'))) process.env.PLAYWRIGHT_BROWSERS_PATH = path.join(HERE, '.pw-browsers');
const URL = 'https://romekromek.github.io/gospodarka-bez-nerwow/';
const pw = await loadPlaywright();
let bad = 0;
const ok = (c, m, d = '') => { console.log((c ? '  OK   ' : '  BŁĄD ') + m + (c ? '' : '  ' + d)); if (!c) bad++; };

for (const [name, launcher, dev] of [['WebKit iPhone', pw.webkit, pw.devices['iPhone 15 Pro']], ['Chromium komputer', pw.chromium, { viewport: { width: 1280, height: 900 } }]]) {
  console.log('== ' + name);
  const browser = await launcher.launch(launcher === pw.chromium ? { executablePath: findBrowser(pw.chromium) } : {});
  try {
    const ctx = await browser.newContext({ ...dev, colorScheme: 'dark' });
    const page = await ctx.newPage();
    const errors = [], reqs = [], failed = [];
    page.on('pageerror', (e) => errors.push(String(e)));
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('request', (r) => reqs.push(r.url()));
    page.on('requestfailed', (r) => failed.push(r.url() + ' ' + (r.failure() || {}).errorText));
    const t0 = Date.now();
    await page.goto(URL, { waitUntil: 'load' });
    await page.waitForTimeout(2500);
    ok(true, 'załadowano w ' + (Date.now() - t0) + ' ms');
    const asof = await page.evaluate(() => document.getElementById('asof').textContent);
    ok(asof === '30.11.2026', 'data danych: ' + asof, asof);
    const nav = (t) => page.evaluate((t) => { const b = [...document.querySelectorAll('[data-tab="' + t + '"]')].find((e) => e.offsetParent); b.click(); }, t);
    for (const t of ['map', 'cal', 'emo', 'pl', 'start']) {
      const t1 = Date.now(); await nav(t); await page.waitForTimeout(400);
      const vis = await page.evaluate((t) => !document.getElementById('tab-' + t).hidden && document.getElementById('tab-' + t).innerText.length > 50, t);
      ok(vis, 'zakładka ' + t + ' widoczna (' + (Date.now() - t1 - 400) + ' ms ponad czekanie)');
    }
    await nav('map'); await page.waitForTimeout(500);
    const map = await page.evaluate(() => {
      const r = (e) => { const b = e.getBoundingClientRect(); return [Math.round(b.x), Math.round(b.width), Math.round(b.height)]; };
      return { base: r(document.querySelector('svg.base')), ov: r(document.getElementById('sv')), nodes: document.querySelectorAll('#nodes g.node').length, left: Math.round(document.getElementById('map').scrollLeft), rt: !!document.querySelector('.rtend') };
    });
    ok(map.nodes === 13 && map.base[1] === map.ov[1] && map.base[2] === map.ov[2] && map.rt, 'mapa: 13 węzłów, warstwy tej samej wielkości, koniec trasy', JSON.stringify(map));
    // węzeł: zaznaczenie i odznaczenie
    await page.evaluate(() => document.getElementById('n-shop').dispatchEvent(new MouseEvent('click', { bubbles: true })));
    await page.waitForTimeout(300);
    const sel = await page.evaluate(() => ({ title: document.getElementById('bt').textContent, m: document.getElementById('mn').textContent, on: document.querySelectorAll('.node.on').length }));
    ok(sel.on === 1 && sel.m === '3,1%', 'węzeł Sklep: ' + sel.title + ' ' + sel.m, JSON.stringify(sel));
    await page.evaluate(() => document.querySelector('#pclose').click());
    await page.locator('#map').click({ position: { x: 50, y: 30 }, force: true }).catch(() => {});
    await page.waitForTimeout(300);
    const des = await page.evaluate(() => document.querySelectorAll('.node.on').length);
    ok(des === 0, 'klik w puste miejsce odznacza węzeł', String(des));
    // wartości w węzłach
    const vals = await page.evaluate(() => Object.fromEntries(STEPS.map((s) => [s.id, s.m])));
    ok(vals.shop === '3,1%' && vals.pump === '+10,1%' && vals.derrick === 'ok. 91 USD' && vals.tree === '4 090 pkt' && vals.sun === '+3,5%', 'wartości węzłów z 30.11', JSON.stringify(vals));
    // kalendarz, okna
    await nav('cal'); await page.waitForTimeout(300);
    await page.evaluate(() => window.calRender('2026-12-01'));
    const cal = await page.evaluate(() => ({ past: !!document.querySelector('#tab-cal .calpast'), res: document.querySelectorAll('#tab-cal .calpast .calres').length }));
    await page.evaluate(() => window.calRender());
    ok(cal.past && cal.res >= 2, 'kalendarz (widok z datą 1.12): sekcja „Minęło” z wynikami z 30.11', JSON.stringify(cal));
    await page.evaluate(() => document.getElementById('mthb').click()); await page.waitForTimeout(300);
    ok(await page.evaluate(() => document.getElementById('mth').open), 'okno „Jak to sprawdzamy” otwiera się');
    await page.mouse.click(3, 3); await page.waitForTimeout(300);
    ok(!(await page.evaluate(() => document.getElementById('mth').open)), 'okno zamyka się po kliknięciu poza nim');
    // pomiary
    const gc = reqs.filter((u) => /gc\.zgo\.at|goatcounter\.com/.test(u));
    ok(gc.some((u) => u.includes('gc.zgo.at/count.js')), 'pomiary: skrypt GoatCounter pobrany', gc.slice(0, 3).join(' '));
    ok(gc.some((u) => u.includes('woodshedsomali.goatcounter.com/count')), 'pomiary: sygnał wysłany do konta woodshedsomali', gc.join(' '));
    ok(!reqs.some((u) => /\.goatcounter\.com/.test(u) && !u.includes('woodshedsomali')), 'pomiary: żadnych innych kont');
    console.log('  żądania GoatCounter:', gc.length, '| nieudane żądania:', failed.length ? failed.slice(0, 4).join(' | ') : 'brak');
    ok(errors.length === 0, 'brak błędów w konsoli i wyjątków', errors.slice(0, 4).join(' | '));
  } catch (e) { bad++; console.log('  BŁĄD wykonania:', String(e).slice(0, 300)); }
  await browser.close();
}
console.log(bad ? 'BŁĘDY: ' + bad : 'WSZYSTKO OK');
process.exit(bad ? 1 : 0);
