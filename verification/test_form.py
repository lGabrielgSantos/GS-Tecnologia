import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        # Set viewport to mobile size as this is where form keyboard types matter most
        context = await browser.new_context(viewport={"width": 375, "height": 667})
        page = await context.new_page()

        await page.goto('file:///app/contato.html')

        # Focus the inputs to show they work correctly
        await page.locator('#toName').fill("John Doe")
        await page.locator('#fromEmail').fill("john@example.com")
        await page.locator('#msg').fill("Hello")

        await page.screenshot(path="verification/form_screenshot.png")

        await browser.close()

asyncio.run(run())
