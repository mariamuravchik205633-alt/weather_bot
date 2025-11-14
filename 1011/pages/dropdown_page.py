from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class DropdownPage(BasePage):
    """Page Object for dropdown/select element interactions"""
    DROPDOWN = (By.ID, "dropdown")

    def select_option_by_value(self, value):
        """Select an option from dropdown by value"""
        dropdown = self.find(*self.DROPDOWN)
        select = Select(dropdown)
        select.select_by_value(value)

    def select_option_by_text(self, text):
        """Select an option from dropdown by visible text"""
        dropdown = self.find(*self.DROPDOWN)
        select = Select(dropdown)
        select.select_by_visible_text(text)

    def get_selected_option_text(self):
        """Get the text of the currently selected option"""
        dropdown = self.find(*self.DROPDOWN)
        select = Select(dropdown)
        return select.first_selected_option.text

