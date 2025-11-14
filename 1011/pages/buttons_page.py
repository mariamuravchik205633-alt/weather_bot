from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ButtonsPage(BasePage):
    DOUBLE_BTN = (By.ID, "doubleClickBtn")
    RIGHT_BTN = (By.ID, "rightClickBtn")
    RESULT_DOUBLE = (By.ID, "doubleClickMessage")
    RESULT_RIGHT = (By.ID, "rightClickMessage")

    def double_click(self):
        btn = self.find(*self.DOUBLE_BTN)
        ActionChains(self.driver).double_click(btn).perform()

    def right_click(self):
        btn = self.find(*self.RIGHT_BTN)
        ActionChains(self.driver).context_click(btn).perform()
