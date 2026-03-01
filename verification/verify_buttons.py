import os
from playwright.sync_api import sync_playwright

def verify_buttons():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Set mobile viewport
        context = browser.new_context(viewport={"width": 375, "height": 667})
        page = context.new_page()

        # Get absolute path to index.html
        file_path = f"file://{os.path.abspath('index.html')}"
        print(f"Loading {file_path}...")
        page.goto(file_path)

        # Wait for the elements to be present
        page.wait_for_selector('button.toggle.icon-menu')

        # Verify button elements exist and are accessible
        menu_btn = page.locator('button.toggle.icon-menu')
        close_btn = page.locator('button.toggle.icon-close')

        # Assertions
        assert menu_btn.count() == 1, "Menu button not found"
        assert close_btn.count() == 1, "Close button not found"

        assert menu_btn.get_attribute('aria-label') == "Abrir menu", "Menu button missing/incorrect aria-label"
        assert close_btn.get_attribute('aria-label') == "Fechar menu", "Close button missing/incorrect aria-label"

        print("Accessibility checks passed: aria-labels are present and correct.")

        # Test focus state on menu button
        menu_btn.focus()
        page.screenshot(path='verification/menu_button_focused.png')
        print("Screenshot of focused menu button saved to verification/menu_button_focused.png")

        # Click menu to open
        menu_btn.click()
        page.wait_for_selector('nav.show')

        # Test focus state on close button
        close_btn.focus()
        page.screenshot(path='verification/close_button_focused.png')
        print("Screenshot of focused close button saved to verification/close_button_focused.png")

        browser.close()
        print("All verification steps completed successfully.")

if __name__ == "__main__":
    verify_buttons()
