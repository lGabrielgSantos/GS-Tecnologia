from playwright.sync_api import sync_playwright
import os

def test_menu_toggle():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch()

        # Create a new context with a mobile viewport
        context = browser.new_context(viewport={"width": 375, "height": 667})
        page = context.new_page()

        # Get the absolute path to index.html
        file_path = f"file://{os.path.abspath('index.html')}"

        # Navigate to the file
        page.goto(file_path)

        # Take a screenshot of the initial state
        page.screenshot(path="verification/screenshot_initial.png")

        # Find the open menu button and click it to ensure it functions and visually checks out
        open_menu_button = page.locator('.toggle.icon-menu')

        # Expect the button to have 'Abrir menu' as aria-label
        assert open_menu_button.get_attribute('aria-label') == 'Abrir menu'
        open_menu_button.click()

        # Wait a moment for animation
        page.wait_for_timeout(500)

        # Take a screenshot of the opened menu state
        page.screenshot(path="verification/screenshot_menu_opened.png")

        # Find the close menu button and verify aria-label
        close_menu_button = page.locator('.toggle.icon-close')
        assert close_menu_button.get_attribute('aria-label') == 'Fechar menu'

        # Focus on the close button to capture focus-visible state
        close_menu_button.focus()
        page.wait_for_timeout(500)
        page.screenshot(path="verification/screenshot_focus_visible.png")

        browser.close()

if __name__ == "__main__":
    test_menu_toggle()
    print("Verification script ran successfully.")