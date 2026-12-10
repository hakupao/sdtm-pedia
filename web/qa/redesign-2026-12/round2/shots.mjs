// Round-2 screenshots. Usage (in web/, preview running on :4321):
//   PW_CHANNEL=chrome node qa/redesign-2026-12/round2/shots.mjs qa/redesign-2026-12/round2 [langs] [pages] [schemes]
import { chromium } from '@playwright/test';
const out = process.argv[2];
const langs = (process.argv[3] || 'zh,en,ja').split(',');
const pages = (process.argv[4] || 'home,guide,platforms,compare').split(',');
const schemes = (process.argv[5] || 'light,dark').split(',');
const PATH = { home: '/', guide: '/guide/user-guide/', platforms: '/platforms/', compare: '/compare/', changelog: '/changelog/' };
const b = await chromium.launch(process.env.PW_CHANNEL ? { channel: process.env.PW_CHANNEL } : {});
for (const scheme of schemes) {
  for (const [vp, w, h] of [['desktop', 1440, 900], ['mobile', 390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: 'reduce', colorScheme: scheme });
    const p = await ctx.newPage();
    for (const lang of langs) {
      for (const pg of pages) {
        await p.goto(`http://localhost:4321/${lang}${PATH[pg]}`, { waitUntil: 'networkidle' });
        const sw = await p.evaluate(() => document.documentElement.scrollWidth);
        if (sw > w) console.log('OVERFLOW', vp, lang, pg, sw);
        const name = `${out}/${lang}_${pg}_${vp}_${scheme}`;
        await p.screenshot({ path: `${name}.jpg`, quality: 75 });
        if (pg === 'home') await p.screenshot({ path: `${name}_full.jpg`, fullPage: true, quality: 70 });
      }
      if (vp === 'mobile') {
        await p.goto(`http://localhost:4321/${lang}/`, { waitUntil: 'networkidle' });
        await p.click('#mobile-nav-toggle');
        await p.screenshot({ path: `${out}/${lang}_menu_mobile_${scheme}.jpg` });
      } else {
        await p.goto(`http://localhost:4321/${lang}/`, { waitUntil: 'networkidle' });
        await p.click('.lm-btn >> nth=0');
        await p.screenshot({ path: `${out}/${lang}_langmenu_desktop_${scheme}.jpg`, quality: 75, clip: { x: 0, y: 0, width: 1440, height: 360 } });
      }
    }
    await ctx.close();
  }
}
await b.close();
