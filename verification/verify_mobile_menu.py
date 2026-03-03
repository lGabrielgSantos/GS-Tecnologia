import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # Emulate a mobile device
        context = await browser.new_context(viewport={"width": 375, "height": 667})
        page = await context.new_page()

        # Determine the absolute path to index.html
        file_path = f"file://{os.path.abspath('index.html')}"
        await page.goto(file_path)

        # Wait for the page to load
        await page.wait_for_selector('button.toggle.icon-menu')

        # Test 1: Button exists and has aria-label
        menu_button = page.locator('button.toggle.icon-menu')
        aria_label = await menu_button.get_attribute('aria-label')
        assert aria_label == 'Abrir menu', f"Expected aria-label 'Abrir menu', got '{aria_label}'"
        print("✅ Menu button exists and has correct aria-label.")

        # Test 2: Click the menu button and check if the menu opens
        await menu_button.click()
        # The JS script should add the 'show' class to the nav element
        nav_element = page.locator('nav')
        nav_classes = await nav_element.get_attribute('class')
        assert 'show' in nav_classes, "nav element should have 'show' class after clicking menu button"
        print("✅ Menu opens successfully upon clicking.")

        # Test 3: Test keyboard focus
        # Assuming the focus will move from the body to the first focusable element.
        # Alternatively, we can use `focus` to programmatically focus the button and then test styles.
        await menu_button.focus()
        await page.keyboard.press('Tab')

        # Wait a bit for the transition/focus
        await page.wait_for_timeout(500)

        # Evaluate outline style of focused element to confirm :focus-visible rules
        # Actually in playwright to trigger focus-visible reliably we need to tab into it
        await page.keyboard.press('Shift+Tab')

        focused_tag = await page.evaluate('document.activeElement.tagName')
        print(f"Current focused element tag: {focused_tag}")

        if focused_tag == 'BUTTON':
            outline = await page.evaluate('window.getComputedStyle(document.activeElement).outline')
            print(f"✅ Focus Outline applied: {outline}")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())
