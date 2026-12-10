import { test, expect } from '@playwright/test';

test('root renders zh landing without a local redirect flash', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveURL('http://localhost:4321/');
  await expect(page.locator('main h1')).toContainText('有出处的回答');
  await expect(page.locator('text=Redirecting')).toHaveCount(0);
  await expect(page.locator('main a[href="/zh/guide/user-guide/"]').first()).toBeVisible();
});
