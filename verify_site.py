from playwright.sync_api import sync_playwright
import os

def run_cuj(page):
    # Load the local index.html file
    path = os.path.abspath("index.html")
    page.goto(f"file://{path}")
    page.wait_for_timeout(2000)

    # 1. Verify Scroll to About
    page.click("a[href='#about']")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/about_section.png")

    # 2. Verify Language Toggle
    page.click("#lang-switch")
    page.wait_for_timeout(500)
    # Check if lang attribute is 'en'
    lang = page.evaluate("document.documentElement.getAttribute('lang')")
    print(f"Current language after toggle: {lang}")
    page.screenshot(path="/home/jules/verification/screenshots/english_version.png")

    # 3. Verify Lightbox
    # Click the first gallery item
    gallery_items = page.query_selector_all(".glightbox")
    if gallery_items:
        gallery_items[0].click()
        page.wait_for_timeout(3000) # Give GLightbox time to animate
        page.screenshot(path="/home/jules/verification/screenshots/lightbox.png")
        # Try to close lightbox with different possible selectors or keyboard
        try:
            # GLightbox close button might be dynamically added
            if page.query_selector(".glightbox-close"):
                page.click(".glightbox-close")
            else:
                page.keyboard.press("Escape")
        except:
            page.keyboard.press("Escape")
        page.wait_for_timeout(1000)

    # 4. Mobile Menu Test
    page.set_viewport_size({"width": 375, "height": 667})
    page.wait_for_timeout(1000)
    page.click("#mobile-menu-btn")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/mobile_menu.png")

    # 5. Navbar Scrolled State
    page.set_viewport_size({"width": 1280, "height": 720})
    page.evaluate("window.scrollTo(0, 100)")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/scrolled_navbar.png")

    # Final screenshot
    page.goto(f"file://{path}")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/verification.png")

if __name__ == "__main__":
    # Ensure screenshot directory exists
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    os.makedirs("/home/jules/verification/videos", exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/home/jules/verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
