from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

URL = "https://practicesoftwaretesting.com"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    response = page.goto(URL, timeout=45000)
    print("status:", response.status)
    print("cf-mitigated:", response.headers.get("cf-mitigated"))
    print("server:", response.headers.get("server"))
    print("title:", page.title())
    print("webdriver:", page.evaluate("navigator.webdriver"))
    print("userAgent:", page.evaluate("navigator.userAgent"))
    try:
        page.locator('[data-test="product-name"]').first.wait_for(timeout=15000)
        print("products visible: True")
    except PlaywrightTimeoutError:
        print("products visible: False")
    browser.close()