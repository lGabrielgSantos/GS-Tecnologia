from playwright.sync_api import sync_playwright, expect

def verify_form():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("file:///app/contato.html")

        # Verify labels match input ids
        labels = page.locator("label").all()
        for label in labels:
            for_attr = label.get_attribute("for")
            print(f"Label 'for' attribute: {for_attr}")

            if for_attr:
                # Find input with corresponding id
                input_el = page.locator(f"#{for_attr}")
                assert input_el.count() == 1, f"Expected 1 element with id '{for_attr}', found {input_el.count()}"
                print(f"✅ Found corresponding input with id: {for_attr}")

        # Check msg input is now a textarea
        textarea_el = page.locator("textarea#msg")
        assert textarea_el.count() == 1, "Expected textarea element with id 'msg'"
        print("✅ Found textarea element with id 'msg'")

        # Check email input is now type email
        email_el = page.locator("input#fromEmail")
        type_attr = email_el.get_attribute("type")
        assert type_attr == "email", f"Expected type 'email' for fromEmail input, got '{type_attr}'"
        print("✅ Found fromEmail input with type 'email'")

        # Take screenshot
        page.screenshot(path="verification/screenshot.png", full_page=True)
        print("✅ Screenshot saved to verification/screenshot.png")

        browser.close()

if __name__ == "__main__":
    verify_form()
