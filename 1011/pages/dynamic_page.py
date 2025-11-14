from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class DynamicPage(BasePage):
    """Page Object for dynamic content loading - demonstrates explicit waits"""
    START_BUTTON = (By.CSS_SELECTOR, "#start button")
    LOADING_INDICATOR = (By.ID, "loading")
    FINISHED_MESSAGE = (By.ID, "finish")

    def click_start(self):
        """Click the start button to trigger dynamic loading"""
        self.click(*self.START_BUTTON)

    def wait_for_loading_to_finish(self, timeout=10):
        """Wait for the loading indicator to disappear and content to appear"""
        # Wait for loading indicator to be visible first
        self.wait.until(EC.presence_of_element_located(self.LOADING_INDICATOR))
        # Then wait for it to disappear and finished message to appear
        self.wait.until(EC.invisibility_of_element_located(self.LOADING_INDICATOR))
        self.wait.until(EC.presence_of_element_located(self.FINISHED_MESSAGE))

    def get_finished_message(self):
        """Get the text of the finished message"""
        return self.find(*self.FINISHED_MESSAGE).text

