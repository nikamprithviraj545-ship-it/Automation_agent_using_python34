from playwright.sync_api import Page, sync_playwright
import os
import re
import json
from datetime import datetime

# --------------------------------------------------------
# SANITIZE FILENAME
# --------------------------------------------------------
def sanitize_filename(text: str) -> str:
    return re.sub(r'[^a-zA-Z0-9_-]', '_', text)

# --------------------------------------------------------
# TAKE SCREENSHOT
# --------------------------------------------------------
def take_screenshot(page, url, folder_path):
    filename = sanitize_filename(url) + ".png"
    filepath = os.path.join(folder_path, filename)
    page.screenshot(path=filepath)
    print(f"📸 Screenshot saved: {filepath}")
    return filepath

# --------------------------------------------------------
# TRACK URL + CAPTURE SCREENSHOTS (GENERATOR)
# WITH PAGE FIX
# --------------------------------------------------------
def track_url_and_capture(url):
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # FIX: attach page to generator
    track_url_and_capture.page = page  

    page.goto(url)
    print("Opened:", page.url)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    root = f"captured_{sanitize_filename(url)}_{timestamp}"
    os.makedirs(root, exist_ok=True)

    previous_url = page.url

    # First screenshot
    first = take_screenshot(page, previous_url, root)
    yield first

    page_count = 1
    print("\n📡 Tracking URL changes... (Browser stays open)\n")

    while True:
        current = page.url

        if current != previous_url:
            folder = os.path.join(root, f"page_{page_count}")
            os.makedirs(folder, exist_ok=True)

            shot = take_screenshot(page, current, folder)
            yield shot

            previous_url = current
            page_count += 1

        page.wait_for_timeout(200)

# --------------------------------------------------------
# BASIC AUTOMATION TOOLS
# --------------------------------------------------------
def click(page: Page, x: int, y: int):
    page.mouse.click(x, y)

def input_text(page: Page, x: int, y: int, text: str):
    page.mouse.click(x, y)
    page.keyboard.press("Control+A")
    page.keyboard.press("Backspace")
    page.keyboard.type(text)

def scroll(page: Page, x: int = 0, y: int = 500):
    page.mouse.wheel(delta_x=x, delta_y=y)

def scroll_to_element(page: Page, selector: str):
    page.locator(selector).scroll_into_view_if_needed()

def scroll_to_bottom(page: Page):
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

def scroll_to_top(page: Page):
    page.evaluate("window.scrollTo(0, 0)")
