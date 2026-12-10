// Round-3 screenshots (quantified platform comparison). Usage (in web/, preview on :4321):
//   PW_CHANNEL=chrome node qa/redesign-2026-12/round3/shots.mjs qa/redesign-2026-12/round3
// Per lang × page × viewport × scheme: a first-screen shot, a shot scrolled to #metrics, and a full page.
import { chromium } from '@playwright/test';
const out = process.argv[2];
const b = await chromium.launch(process.env.PW_CHANNEL ? { channel: process.env.PW_CHANNEL } : {});
for (const scheme of ['light', 'dark']) {
  for (const [vp, w, h] of [['desktop', 1440, 900], ['mobile', 390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: 'reduce', colorScheme: scheme });
    const p = await ctx.newPage();
    for (const lang of ['zh', 'en', 'ja']) {
      for (const pg of ['platforms', 'compare']) {
        await p.goto(`http://localhost:4321/${lang}/${pg}/`, { waitUntil: 'networkidle' });
        const sw = await p.evaluate(() => document.documentElement.scrollWidth);
        if (sw > w) console.log('OVERFLOW', vp, lang, pg, sw);
        const name = `${out}/${lang}_${pg}_${vp}_${scheme}`;
        if (pg === 'platforms') {
          await p.locator('#platforms .grid').scrollIntoViewIfNeeded();
          await p.evaluate(() => document.querySelector('#platforms')?.scrollIntoView());
          await p.screenshot({ path: `${name}_cards.jpg`, quality: 75 });
        }
        await p.evaluate(() => document.querySelector('#metrics')?.scrollIntoView());
        await p.screenshot({ path: `${name}_metrics.jpg`, quality: 75 });
        await p.screenshot({ path: `${name}_full.jpg`, fullPage: true, quality: 70 });
      }
    }
    await ctx.close();
  }
}
await b.close();
