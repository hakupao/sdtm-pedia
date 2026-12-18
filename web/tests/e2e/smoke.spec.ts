import { test, expect } from '@playwright/test';

test.describe('landing', () => {
  for (const lang of ['zh', 'en', 'ja'] as const) {
    test(`/${lang}/ renders the showcase sections`, async ({ page }) => {
      await page.goto(`/${lang}/`);
      await expect(page.locator('main h1')).toBeVisible();
      for (const id of ['demo', 'why', 'how', 'kb', 'arch', 'eval', 'author']) {
        const loc = page.locator(`main #${id}`);
        await loc.scrollIntoViewIfNeeded();
        await expect(loc).toBeVisible();
      }
      // 63 domain cards, filterable by observation class.
      const cards = page.locator('main .dom');
      await expect(cards).toHaveCount(63);
      await page.locator('main .chip[data-c="Events"]').click();
      await expect(page.locator('main .dom:visible')).toHaveCount(7);
      await page.locator('main .chip[data-c="*"]').click();
      await expect(page.locator('main .dom:visible')).toHaveCount(63);
      // Stale release wording must be gone.
      await expect(page.locator('body')).not.toContainText('V1.0 RELEASE');
      await expect(page.locator('body')).not.toContainText('内部发布版');
      await expect(page.locator('body')).not.toContainText('Internal release');
      const readme = lang === 'zh' ? 'README_CN.md' : 'README.md';
      await expect(page.locator(`main .hero a[href="https://github.com/hakupao/sdtm-pedia/blob/main/${readme}"]`)).toBeVisible();
      await expect(page.locator('main #eval a[href$="/docs/project_details.md#evaluation"]')).toHaveCount(1);
      await expect(page.locator(`main a[href="/${lang}/platforms/"]`)).toHaveCount(1);
      await expect(page.locator('main .hero .btn.primary')).toHaveCSS('font-weight', '600');
      // Header and footer carry the author and both sites.
      await expect(page.locator('footer a[href="https://bojiang.org"]')).toHaveCount(1);
      await expect(page.locator('footer a[href="https://sdtm.bojiang.org"]').first()).toBeVisible();
    });

    test(`/${lang}/platforms/ shows the four deployment options (v1.6 candidate, v1.5 downloads)`, async ({ page }) => {
      await page.goto(`/${lang}/platforms/`);
      await expect(page.locator('main h1')).toBeVisible();
      await expect(page.locator('#platforms')).toHaveCount(1);
      await expect(page.locator('#platforms .plat')).toHaveCount(4);
      for (const key of ['claude', 'chatgpt', 'gemini', 'notebooklm']) {
        await expect(page.locator(`#platforms .plat a[href="/${lang}/deploy/${key}/"]`)).toHaveCount(1);
      }
      // Claude Skills is not offered in v1.5 (claude.ai caps a skill ZIP at 200 files): no card, no link.
      await expect(page.locator('a[href*="claude-skill"], a[href*="sdtm-pedia-skill"]')).toHaveCount(0);
      await expect(page.locator('main')).not.toContainText('Claude Skills');
      // Each card states its knowledge-base version: the v1.6 candidate is built from kb-2026.11.28
      // (downloads below stay on v1.5 until v1.6 is published).
      await expect(page.locator('#platforms .kbv')).toHaveCount(4);
      await expect(page.locator('#platforms .kbv', { hasText: '2026-11-28' })).toHaveCount(4);
      // Retired GPT / Gem demo links are gone.
      await expect(page.locator('a[href*="chatgpt.com/g/"], a[href*="gemini.google.com/gem/"]')).toHaveCount(0);
      // v1.5 release published: one download link per bundle, pointing at the v1.5 assets; no pending notice.
      await expect(page.locator('#downloads a[href*="/releases/download/v1.5/"]')).toHaveCount(4);
      for (const key of ['claude', 'chatgpt', 'gemini', 'notebooklm']) {
        await expect(page.locator(`#downloads a[href$="/releases/download/v1.5/${key}_bundle_v1.5.zip"]`)).toHaveCount(1);
      }
      await expect(page.locator('#downloads .notice')).toHaveCount(0);
      await expect(page.locator('#compare tbody tr')).toHaveCount(4);
      // Quantified comparison: score (or "not tested") on every card, four score bars, breakdown table.
      await expect(page.locator('#platforms .kpi')).toHaveCount(4);
      await expect(page.locator('#platforms .kpi .untested')).toHaveCount(0);
      await expect(page.locator('#metrics .bar')).toHaveCount(4);
      await expect(page.locator('#metrics .bar[data-platform="claude"] .val b')).toHaveText('17');
      await expect(page.locator('#metrics .bar[data-platform="chatgpt"] .val b')).toHaveText('16.5');
      await expect(page.locator('#metrics tbody tr')).toHaveCount(5);
      await expect(page.locator('#compare tbody')).toContainText('17/17');
    });

    test(`/${lang}/compare/ shows the quantified comparison and the full table`, async ({ page }) => {
      await page.goto(`/${lang}/compare/`);
      await expect(page.locator('#metrics .bar')).toHaveCount(4);
      await expect(page.locator('#metrics .m-notes li')).toHaveCount(6);
      await expect(page.locator('#dimensions tbody tr')).toHaveCount(11);
      await expect(page.locator('#dimensions thead th')).toHaveCount(5);
      await expect(page.locator('main')).not.toContainText('Claude Skills');
      await expect(page.locator('#dimensions tbody')).toContainText('16.5/17');
    });

    test(`/${lang}/deploy/* renders all four tutorials`, async ({ page }) => {
      for (const key of ['claude', 'chatgpt', 'gemini', 'notebooklm']) {
        await page.goto(`/${lang}/deploy/${key}/`);
        await expect(page.locator('article h1').first()).toBeVisible();
        await expect(page.locator('article')).toContainText('2026-12-10');
      }
    });

    test(`/${lang}/platforms/ and /compare/ fit a phone screen`, async ({ page }) => {
      await page.setViewportSize({ width: 360, height: 780 });
      for (const path of ['platforms', 'compare']) {
        await page.goto(`/${lang}/${path}/`);
        const sw = await page.evaluate(() => document.documentElement.scrollWidth);
        expect(sw, `${path} scrollWidth`).toBeLessThanOrEqual(360);
      }
    });
  }
});

test('ja landing and demo guide do not expose known Chinese-source strings', async ({ page }) => {
  await page.goto('/ja/');
  await expect(page.locator('main')).not.toContainText('精确变量+推理');
  await expect(page.locator('main')).not.toContainText('团队共享');
  await expect(page.locator('main')).not.toContainText('20 file 硬限');
  await expect(page.locator('main')).not.toContainText('默认开');

  await page.goto('/ja/guide/demo-questions/');
  await expect(page.locator('article h1')).toContainText('例示質問');
  await expect(page.locator('article')).not.toContainText('4 平台访问');
  await expect(page.locator('article')).not.toContainText('题型分布');
  await expect(page.locator('article')).not.toContainText('核心事实必中');
  await expect(page.locator('article')).not.toContainText('主动识破');
});

test('guide release docs have first-class zh/en/ja versions instead of fallback banners', async ({ page }) => {
  const routes = [
    ['/zh/guide/demo-questions/', '示例问题'],
    ['/en/guide/demo-questions/', 'Example Questions'],
    ['/ja/guide/demo-questions/', '例示質問'],
    ['/zh/guide/known-limitations/', '已知限制'],
    ['/en/guide/known-limitations/', 'Known Limitations'],
    ['/ja/guide/known-limitations/', '既知の制限'],
    ['/zh/changelog/', '变更说明'],
    ['/en/changelog/', 'Changelog'],
    ['/ja/changelog/', '変更履歴'],
  ] as const;

  for (const [route, heading] of routes) {
    await page.goto(route);
    await expect(page.locator('article h1').first()).toContainText(heading);
    await expect(page.locator('article')).not.toContainText('translation pending');
    await expect(page.locator('article')).not.toContainText('翻译待补');
    await expect(page.locator('article')).not.toContainText('翻訳準備中');
  }
});

test('mobile menu closes after following an in-page link', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/zh/');
  const toggle = page.locator('#mobile-nav-toggle');
  const menu = page.locator('#mobile-nav-content');
  await expect(menu).toBeHidden();
  await toggle.click();
  await expect(menu).toBeVisible();
  await expect(toggle).toHaveAttribute('aria-expanded', 'true');
  // The search button stays in the bar; the menu holds links, language, theme and the CTA.
  await expect(page.getByRole('button', { name: '搜索' })).toBeVisible();
  await expect(menu.getByRole('link', { name: 'English' })).toBeVisible();
  await expect(menu.locator('.seg-btn')).toHaveCount(3);
  await menu.locator('a[href="/zh/#kb"]').click();
  await expect(menu).toBeHidden();
  await expect(toggle).toHaveAttribute('aria-expanded', 'false');
});

test('docs reader renders user-guide in zh', async ({ page }) => {
  await page.goto('/zh/guide/user-guide');
  await expect(page.locator('article h1')).toBeVisible();
  await expect(page.locator('aside').first()).toBeVisible();
});

test('link-resolution: every <a> in main resolves ≠404 across landing + guide + changelog', async ({ page, request }) => {
  const routes = [
    '/zh/', '/en/', '/ja/', '/zh/platforms/',
    '/zh/guide/user-guide', '/zh/changelog',
    // README pages in all 3 langs — these contain the non-.md relative refs
    // (./self_deploy/) that must be dropped by the rewrite plugin.
    '/zh/guide/readme', '/en/guide/readme', '/ja/guide/readme',
  ];
  const seen = new Set<string>();
  for (const route of routes) {
    await page.goto(route);
    const hrefs = await page.locator('main a[href], article a[href]').evaluateAll(
      (els) => els.map((e) => (e as HTMLAnchorElement).getAttribute('href') || '')
    );
    for (const href of hrefs) {
      if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('http')) continue;
      const url = href.startsWith('/') ? href : new URL(href, `http://localhost:4321${route}`).pathname;
      if (seen.has(url)) continue;
      seen.add(url);
      const resp = await request.get(url);
      expect(resp.status(), `dead link: ${url} (from ${route})`).toBeLessThan(400);
    }
  }
  expect(seen.size).toBeGreaterThan(0);
});
