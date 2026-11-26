import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


def start_browser():
    options = webdriver.ChromeOptions()
    # Keep user data to preserve login session
    options.add_argument("--user-data-dir=./chrome-data")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Suppress logs
    options.add_argument("--log-level=3")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get("https://web.whatsapp.com")
    return driver


def wait_for_login(driver, timeout=180):
    """Wait until WhatsApp Web is logged in (chat input appears)."""
    for _ in range(timeout):
        try:
            driver.find_element(By.XPATH, "//div[@role='textbox']")
            return True
        except Exception:
            time.sleep(1)
    return False


def main():
    while True:
        driver = start_browser()
        print("[+] Opened browser. Scan the QR code with your phone.")
        if not wait_for_login(driver):
            print("[-] Login timed out. Restarting...")
            driver.quit()
            continue
        print("[+] Logged in! Bot is now running.")
        try:
            while True:
                time.sleep(30)
                # Detect if WhatsApp asks to scan QR again (session lost)
                if "qr code" in driver.page_source.lower():
                    print("[!] Session lost, need to re‑login.")
                    break
        finally:
            driver.quit()
        print("[*] Reconnecting...")


if __name__ == "__main__":
    main()
