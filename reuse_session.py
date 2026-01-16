from playwright.sync_api import sync_playwright

SESSION_FILE = "storage_state.json"

def reuse_session(test_url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state=SESSION_FILE)
        page = context.new_page()

        page.goto(test_url)
        print("If you are logged in automatically → SUCCESS")

        page.wait_for_timeout(10000)
        browser.close()


if __name__ == "__main__":
    url = input("Enter URL to test session: ").strip()
    reuse_session(url)
