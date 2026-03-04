const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ headless: true });
  // Need to test mobile breakpoint (e.g. 375x667)
  const context = await browser.newContext({
    viewport: { width: 375, height: 667 }
  });
  const page = await context.newPage();

  const filePath = `file://${path.resolve(__dirname, '../index.html')}`;
  console.log(`Loading: ${filePath}`);
  await page.goto(filePath);

  // Wait for the icon-menu button
  const iconMenu = page.locator('.toggle.icon-menu');
  await iconMenu.waitFor({ state: 'visible' });

  // Test keyboard navigation to trigger focus-visible
  await page.keyboard.press('Tab'); // Tabbing to Skip links/Logo
  await page.keyboard.press('Tab'); // Tabbing to icon-menu?

  // Or force focus
  await iconMenu.focus();
  await page.screenshot({ path: 'verification/menu-focused.png' });
  console.log("Captured focused menu toggle.");

  // Click it
  await iconMenu.click();
  console.log("Clicked menu toggle.");

  // Wait for the icon-close button
  const iconClose = page.locator('.toggle.icon-close');
  await iconClose.waitFor({ state: 'visible' });

  // Force focus to icon-close
  await iconClose.focus();
  await page.screenshot({ path: 'verification/close-focused.png' });
  console.log("Captured focused close toggle.");

  await browser.close();
})();
