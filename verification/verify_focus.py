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

    # The logo is the first focusable element. Press Tab to focus it.
    page.keyboard.press('Tab')

    # Press Tab again to focus the toggle menu button.
    page.keyboard.press('Tab')

    # Wait for a moment to let the focus state render
    page.wait_for_timeout(1000)

    # Take screenshot
    page.screenshot(path="verification/focus_visible_test.png")

    # Print the outer HTML of the focused element to verify it's the right one
    focused_element_html = page.evaluate("() => document.activeElement.outerHTML")
    print(f"Focused element: {focused_element_html}")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
