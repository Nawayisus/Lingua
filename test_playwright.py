from playwright.sync_api import sync_playwright

def test_dropzone_accessibility():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Block external resources to speed up load
        page.route("**/*", lambda route: route.abort() if route.request.resource_type in ["image", "stylesheet", "font"] else route.continue_())

        page.goto("http://localhost:8080")

        dropzone = page.locator("#dropZone")

        # Test 1: Ensure attributes are present
        assert dropzone.get_attribute("role") == "button", "Missing role='button'"
        assert dropzone.get_attribute("tabindex") == "0", "Missing tabindex='0'"
        assert dropzone.get_attribute("aria-label") == "Área para cargar documento", "Missing aria-label"

        # Setup file chooser listener to verify file dialog is triggered
        with page.expect_file_chooser() as fc_info:
            dropzone.click()

        print("Click interaction verified.")

        # Test keyboard interaction (Enter)
        dropzone.focus()
        with page.expect_file_chooser() as fc_info:
            dropzone.press("Enter")

        print("Enter key interaction verified.")

        # Test keyboard interaction (Space)
        dropzone.focus()
        with page.expect_file_chooser() as fc_info:
            dropzone.press("Space")

        print("Space key interaction verified.")

        browser.close()

if __name__ == "__main__":
    test_dropzone_accessibility()
    print("All tests passed.")
