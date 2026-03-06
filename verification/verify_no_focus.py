from playwright.sync_api import sync_playwright
import os

def run(playwright):
    browser = playwright.chromium.launch()
    # Create context with mobile viewport
    context = browser.new_context(viewport={"width": 375, "height": 667})
    page = context.new_page()

    # Load local file
    filepath = os.path.abspath("index.html")
    page.goto(f"file://{filepath}")

    page.wait_for_timeout(1000)

    # Take screenshot
    page.screenshot(path="verification/no_focus_test.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
