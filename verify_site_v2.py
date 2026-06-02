import os
from playwright.sync_api import sync_playwright

def verify_site():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={'width': 1280, 'height': 800})
        page = context.new_page()

        # Load the local file
        file_path = f"file://{os.getcwd()}/index.html"
        page.goto(file_path)

        # 1. Verify Desktop Layout
        page.screenshot(path="/home/jules/verification/screenshots/desktop_v2.png", full_page=True)
        print("Desktop screenshot saved.")

        # 2. Verify Language Toggle (Desktop)
        # Note: In the new HTML, the button calls toggleLanguage() directly.
        # It doesn't have an ID, but we can find it by text or class.
        lang_btn = page.locator("button:has-text('EN')").first
        lang_btn.click()
        page.wait_for_timeout(500)
        page.screenshot(path="/home/jules/verification/screenshots/english_v2.png", full_page=True)
        print("English version screenshot saved.")

        # 3. Verify Mobile Layout
        page.set_viewport_size({'width': 375, 'height': 667})
        page.wait_for_timeout(500)
        page.screenshot(path="/home/jules/verification/screenshots/mobile_v2.png", full_page=True)
        print("Mobile screenshot saved.")

        # 4. Verify WhatsApp Button visibility
        wa_btn = page.locator(".whatsapp-float")
        if wa_btn.is_visible():
            print("WhatsApp button is visible.")
        else:
            print("WhatsApp button NOT visible.")

        # 5. Verify Contact Form
        form = page.locator("form")
        if form.is_visible():
            print("Contact form is visible.")
        else:
            print("Contact form NOT visible.")

        browser.close()

if __name__ == "__main__":
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    verify_site()
