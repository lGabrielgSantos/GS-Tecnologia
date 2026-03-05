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

        await page.keyboard.press("Tab")
        await page.keyboard.press("Tab")

        focused = await page.evaluate("document.activeElement.className")
        print(f"Focused element class: {focused}")

        await page.screenshot(path="verification/focus-visible-open2.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())