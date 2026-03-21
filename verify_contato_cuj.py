import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(record_video_dir="verification/video")
        page = await context.new_page()

        file_path = f"file://{os.path.abspath('contato.html')}"
        await page.goto(file_path)
        await page.wait_for_timeout(500)

        # Click on the label and verify that the input is focused
        await page.click('label[for="toName"]')
        await page.wait_for_timeout(500)

        await page.click('label[for="fromEmail"]')
        await page.wait_for_timeout(500)

        await page.click('label[for="msg"]')
        await page.wait_for_timeout(500)

        await page.screenshot(path="verification/verification.png", full_page=True)
        await page.wait_for_timeout(1000)

        await context.close()
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
