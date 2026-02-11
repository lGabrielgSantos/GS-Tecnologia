from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Get absolute path to index.html
        cwd = os.getcwd()
        url = f"file://{cwd}/index.html"

        print(f"Navigating to {url}")
        page.goto(url)

        # Verify menu toggle button
        menu_btn = page.locator("button.toggle.icon-menu")
        print("Checking menu button...")
        if menu_btn.count() == 0:
            print("ERROR: Menu button not found!")
        else:
            aria_label = menu_btn.get_attribute("aria-label")
            print(f"Menu button found. aria-label: {aria_label}")
            if aria_label != "Abrir menu":
                print(f"ERROR: Expected 'Abrir menu', got '{aria_label}'")

        # Verify close toggle button
        close_btn = page.locator("button.toggle.icon-close")
        print("Checking close button...")
        if close_btn.count() == 0:
            print("ERROR: Close button not found!")
        else:
            aria_label = close_btn.get_attribute("aria-label")
            print(f"Close button found. aria-label: {aria_label}")
            if aria_label != "Fechar menu":
                print(f"ERROR: Expected 'Fechar menu', got '{aria_label}'")

        # Take screenshot of the header
        header = page.locator("#header")
        header.screenshot(path="verification/header.png")
        print("Screenshot saved to verification/header.png")

        # Mobile view verification
        print("Switching to mobile view...")
        page.set_viewport_size({"width": 375, "height": 812})
        header.screenshot(path="verification/header_mobile.png")
        print("Mobile screenshot saved to verification/header_mobile.png")

        browser.close()

if __name__ == "__main__":
    run()
