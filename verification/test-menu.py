import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={"width": 375, "height": 667})
        page = await context.new_page()

        filepath = f"file://{os.path.abspath('index.html')}"
        print(f"Navigating to {filepath}")
        await page.goto(filepath)

        print("Testing open menu toggle...")
        open_menu_toggle = page.locator(".icon-menu")
        await open_menu_toggle.wait_for(state="visible")

        print("Simulating keyboard navigation...")
        await page.keyboard.press("Tab")
        await page.keyboard.press("Tab")
        await page.keyboard.press("Tab")
        await page.keyboard.press("Tab")
        await page.keyboard.press("Tab")
        await page.keyboard.press("Tab")

        await page.screenshot(path="verification/focus-visible-open.png")
        print("Took screenshot of focus-visible state on open menu toggle.")

        print("Clicking to open menu...")
        await open_menu_toggle.click()

        print("Waiting for close menu toggle to be visible...")
        close_menu_toggle = page.locator(".icon-close")
        await close_menu_toggle.wait_for(state="visible")

        await page.screenshot(path="verification/menu-opened.png")
        print("Took screenshot of opened menu.")

        print("Testing close menu toggle...")
        await close_menu_toggle.click()

        print("Waiting for close menu toggle to be hidden...")
        await close_menu_toggle.wait_for(state="hidden")

        await page.screenshot(path="verification/menu-closed.png")
        print("Took screenshot of closed menu.")

        await browser.close()
        print("Tests completed successfully.")

if __name__ == "__main__":
    asyncio.run(main())