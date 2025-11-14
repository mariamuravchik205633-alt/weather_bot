import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def test_open_site():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    try:
        driver.get("https://www.saucedemo.com/")
        time.sleep(2)  # brief pause so you can see the window
        assert "Swag" in driver.title
        print(f"Success: opened saucedemo, title = '{driver.title}'")
    finally:
        driver.quit()


if __name__ == "__main__":
    test_open_site()