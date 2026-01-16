from playwright.sync_api import sync_playwright
import os

SESSION_FILE = "storage_state.json"

def save_session(login_url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,   # MUST be False for manual login
            slow_mo=50        # Makes actions human-like
        )

        context = browser.new_context()
        page = context.new_page()

        print(f"Opening login page: {login_url}")
        page.goto(login_url)

        print("PLEASE LOGIN MANUALLY IN THE OPENED BROWSER")
        print("After login, wait for dashboard to load")

        # Wait until YOU confirm login
        input("Press ENTER after login is complete...")

        context.storage_state(path=SESSION_FILE)
        print(f"Session saved successfully: {SESSION_FILE}")

        browser.close()


if __name__ == "__main__":
    url = input("Enter login URL: ").strip()
    save_session(url)
