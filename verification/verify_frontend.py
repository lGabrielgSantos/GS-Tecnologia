import os
from playwright.sync_api import sync_playwright

def verify_contact_form():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        file_url = f"file://{os.path.abspath('contato.html')}"
        page.goto(file_url)

        page.wait_for_selector('.form-group')

        # Take a screenshot to verify the form visually
        page.locator('#home').screenshot(path='verification/contato-form.png')

        browser.close()

if __name__ == "__main__":
    verify_contact_form()
