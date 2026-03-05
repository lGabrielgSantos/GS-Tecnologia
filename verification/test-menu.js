const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const context = await browser.newContext({
    viewport: { width: 375, height: 667 } // Mobile viewport to show the menu
  });
  const page = await context.newPage();

  const filePath = `file://${path.resolve(__dirname, '../index.html')}`;
  console.log(`Navigating to ${filePath}`);
  await page.goto(filePath);

  console.log('Testing open menu toggle...');
  const openMenuToggle = page.locator('.icon-menu');
  await openMenuToggle.waitFor({ state: 'visible' });

  // Simulate keyboard navigation to trigger :focus-visible
  await page.keyboard.press('Tab');
  await page.keyboard.press('Tab');
  await page.keyboard.press('Tab');
  await page.keyboard.press('Tab');
  await page.keyboard.press('Tab');

  // Take a screenshot of the focus state
  await page.screenshot({ path: path.join(__dirname, 'focus-visible-open.png') });
  console.log('Took screenshot of focus-visible state on open menu toggle.');

  console.log('Clicking to open menu...');
  await openMenuToggle.click();

  console.log('Waiting for close menu toggle to be visible...');
  const closeMenuToggle = page.locator('.icon-close');
  await closeMenuToggle.waitFor({ state: 'visible' });

  // Take a screenshot of the open menu
  await page.screenshot({ path: path.join(__dirname, 'menu-opened.png') });
  console.log('Took screenshot of opened menu.');

  console.log('Testing close menu toggle...');
  await closeMenuToggle.click();

  // Wait for it to disappear
  await closeMenuToggle.waitFor({ state: 'hidden' });

  // Take a screenshot of the closed menu
  await page.screenshot({ path: path.join(__dirname, 'menu-closed.png') });
  console.log('Took screenshot of closed menu.');

  await browser.close();
  console.log('Tests completed successfully.');
})();
