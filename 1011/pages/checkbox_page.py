from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckboxPage(BasePage):
    """Page Object for checkbox interactions"""
    CHECKBOX_1 = (By.CSS_SELECTOR, "input[type='checkbox']:first-of-type")
    CHECKBOX_2 = (By.CSS_SELECTOR, "input[type='checkbox']:last-of-type")

    def is_checkbox_checked(self, checkbox_num):
        """Check if a checkbox is selected (1 or 2)"""
        if checkbox_num == 1:
            return self.find(*self.CHECKBOX_1).is_selected()
        else:
            return self.find(*self.CHECKBOX_2).is_selected()

    def toggle_checkbox(self, checkbox_num):
        """Toggle a checkbox (1 or 2)"""
        if checkbox_num == 1:
            self.click(*self.CHECKBOX_1)
        else:
            self.click(*self.CHECKBOX_2)

