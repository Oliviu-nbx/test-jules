from playwright.sync_api import sync_playwright
import os

def run_cuj(page):
    # Load the local index.html file
    path = os.path.abspath("index.html")
    page.goto(f"file://{path}")
    page.wait_for_timeout(1000)

    # 1. Verify Scroll to About
    page.click("a[href='#about']")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/about_section.png")

    # 2. Verify Rooms Section
    page.click("a[href='#rooms']")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/rooms_section.png")

    # 3. Verify Surroundings Section
    page.click("a[href='#surroundings']")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/surroundings_section.png")

    # 4. Verify Language Toggle
    page.click("#lang-switch")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/english_version.png")

    # 5. Verify Lightbox
    # Click the first gallery item
    gallery_items = page.query_selector_all("#gallery .group")
    if gallery_items:
        gallery_items[0].click()
        page.wait_for_timeout(1000)
        page.screenshot(path="/home/jules/verification/screenshots/lightbox.png")
        # Close lightbox
        page.click("#lightbox button")
        page.wait_for_timeout(500)

    # 6. Mobile Menu Test
    page.set_viewport_size({"width": 375, "height": 667})
    page.wait_for_timeout(500)
    page.click("#mobile-menu-btn")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/mobile_menu.png")

    # Final screenshot
    page.set_viewport_size({"width": 1280, "height": 720})
    page.goto(f"file://{path}")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/verification.png")

if __name__ == "__main__":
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
