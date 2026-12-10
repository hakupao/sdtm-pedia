import { chromium } from '@playwright/test';
const out = process.argv[2];
const routes = (process.argv[3] || '/zh/').split(',');
const scheme = process.argv[4] || 'light';
const b = await chromium.launch(process.env.PW_CHANNEL ? { channel: process.env.PW_CHANNEL } : {});
for (const [name, w, h] of [['desktop', 1440, 900], ['mobile', 390, 844]]) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: 'reduce', colorScheme: scheme });
  const p = await ctx.newPage();
  for (const r of routes) {
    await p.goto('http://localhost:4321' + r, { waitUntil: 'networkidle' });
    const tag = r.replace(/\//g, '_').replace(/^_|_$/g, '') || 'root';
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(name, r, 'scrollWidth', sw);
    await p.screenshot({ path: `${out}/${tag}_${name}${scheme==='dark'?'_dark':''}.png` });
    await p.screenshot({ path: `${out}/${tag}_${name}${scheme==='dark'?'_dark':''}_full.png`, fullPage: true });
  }
  await ctx.close();
}
await b.close();
