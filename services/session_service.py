import os
import logging
from playwright.sync_api import sync_playwright


BASE_SESSION_DIR = "sessions"


# Ensure folders exist
os.makedirs("logs", exist_ok=True)
os.makedirs("sessions", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def generate_session(login_url: str, session_name: str):
    session_path = os.path.join(BASE_SESSION_DIR, f"{session_name}.json")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context()
        page = context.new_page()

        logging.info(f"Opening login URL: {login_url}")
        page.goto(login_url, timeout=60000)

        print("LOGIN MANUALLY IN THE BROWSER")
        input("Press ENTER after login is complete...")

        context.storage_state(path=session_path)
        logging.info(f"Session saved: {session_path}")

        browser.close()

    return session_path
