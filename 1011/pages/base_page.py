import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=20):
        """
        BasePage with increased timeout for better reliability.
        Timeout increased to 20 seconds to handle slow network or site load.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url, retries=3, wait_after_load=2):
        """
        Open URL with retry logic for network issues.
        
        Args:
            url: URL to open
            retries: Number of retry attempts
            wait_after_load: Seconds to wait after page load
        """
        last_exception = None
        for attempt in range(retries):
            try:
                self.driver.get(url)
                # Wait for page to load
                time.sleep(wait_after_load)
                
                # Check if page loaded successfully (not error page)
                page_source = self.driver.page_source.lower()
                if "503" in page_source or "service unavailable" in page_source:
                    raise Exception("Site returned 503 Service Unavailable")
                
                return
            except Exception as e:
                last_exception = e
                if attempt < retries - 1:
                    wait_time = (attempt + 1) * 3  # Exponential backoff
                    time.sleep(wait_time)
                    continue
                # On last attempt, raise the exception
                raise TimeoutException(
                    f"Failed to load {url} after {retries} attempts. Last error: {str(e)}"
                ) from last_exception

    def find(self, by, locator, timeout=None):
        """
        Find element with optional custom timeout.
        """
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        try:
            return wait.until(EC.presence_of_element_located((by, locator)))
        except TimeoutException:
            # Try to get current URL for debugging
            current_url = self.driver.current_url
            raise TimeoutException(
                f"Element not found: {locator} on page {current_url}"
            )

    def click(self, by, locator, timeout=None):
        """
        Click element with optional custom timeout.
        """
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        wait.until(EC.element_to_be_clickable((by, locator))).click()

    def type(self, by, locator, text):
        """
        Type text into element.
        """
        el = self.find(by, locator)
        el.clear()
        el.send_keys(text)
