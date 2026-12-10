import { test, expect } from '@playwright/test';

// `/` picks the language: remembered manual pick > browser language (zh/ja/en) > English.
for (const [locale, expected] of [['zh-CN', 'zh'], ['ja-JP', 'ja'], ['en-US', 'en'], ['de-DE', 'en'], ['fr-FR', 'en']] as const) {
  test.describe(`browser locale ${locale}`, () => {
    test.use({ locale });
    test(`/ goes to /${expected}/`, async ({ page }) => {
      await page.goto('/');
      await expect(page).toHaveURL(`http://localhost:4321/${expected}/`);
      await expect(page.locator('main h1')).toBeVisible();
    });
  });
}

test.describe('remembered choice', () => {
  test.use({ locale: 'zh-CN' });
  test('a language picked by hand wins over the browser; "follow system" forgets it', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto('/zh/');
    await page.locator('.lm-btn').click();
    await page.locator('.lm-pop a[hreflang="ja"]').click();
    await expect(page).toHaveURL('http://localhost:4321/ja/');
    await page.goto('/');
    await expect(page).toHaveURL('http://localhost:4321/ja/');
    // Follow system → back to the browser language (zh).
    await page.locator('.lm-btn').click();
    await page.locator('.lm-pop button[aria-pressed]').click();
    await expect(page).toHaveURL('http://localhost:4321/zh/');
    await page.goto('/');
    await expect(page).toHaveURL('http://localhost:4321/zh/');
  });

  test('deep links are never redirected', async ({ page }) => {
    await page.goto('/en/guide/user-guide/');
    await expect(page).toHaveURL('http://localhost:4321/en/guide/user-guide/');
  });
});

test.describe('theme', () => {
  test.use({ colorScheme: 'dark' });
  test('follows the OS by default; manual light overrides it', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto('/en/');
    const bg = () => page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    // background has a 250ms transition, so poll.
    await expect.poll(bg).toBe('rgb(11, 17, 32)');
    await page.locator('.wide-only .seg-btn[aria-label="Light"]').click();
    await expect.poll(bg).toBe('rgb(255, 255, 255)');
    await page.reload();
    await expect.poll(bg).toBe('rgb(255, 255, 255)');
  });
});

test('no font-size control anywhere', async ({ page }) => {
  for (const r of ['/zh/', '/en/guide/user-guide/']) {
    await page.goto(r);
    await expect(page.locator('[data-fontsize], nav[aria-label="字号"], nav[aria-label="Font size"]')).toHaveCount(0);
  }
});
