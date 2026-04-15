from playwright.sync_api import sync_playwright

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the local HTML file
        page.goto("file:///app/contato.html")

        # Verify focus
        page.keyboard.press("Tab")
        page.keyboard.press("Tab") # Skip to inputs, adjust as necessary
        # Just focus the first input directly for reliability
        page.locator("#toName").focus()
        active_id = page.evaluate("document.activeElement.id")
        print(f"Active element ID after focus: {active_id}")

        # Screenshot
        page.screenshot(path="verification/screenshot.png")

        browser.close()

if __name__ == "__main__":
    verify()
