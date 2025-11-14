from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AlertPage(BasePage):
    """Page Object for JavaScript alert interactions"""
    JS_ALERT_BUTTON = (By.CSS_SELECTOR, "button[onclick='jsAlert()']")
    JS_CONFIRM_BUTTON = (By.CSS_SELECTOR, "button[onclick='jsConfirm()']")
    JS_PROMPT_BUTTON = (By.CSS_SELECTOR, "button[onclick='jsPrompt()']")
    RESULT = (By.ID, "result")

    def click_js_alert(self):
        """Click the JavaScript Alert button"""
        self.click(*self.JS_ALERT_BUTTON)

    def click_js_confirm(self):
        """Click the JavaScript Confirm button"""
        self.click(*self.JS_CONFIRM_BUTTON)

    def click_js_prompt(self):
        """Click the JavaScript Prompt button"""
        self.click(*self.JS_PROMPT_BUTTON)

    def accept_alert(self):
        """Accept the current alert"""
        alert = Alert(self.driver)
        alert.accept()

    def dismiss_alert(self):
        """Dismiss the current alert"""
        alert = Alert(self.driver)
        alert.dismiss()

    def send_text_to_alert(self, text):
        """Send text to a prompt alert"""
        alert = Alert(self.driver)
        alert.send_keys(text)
        alert.accept()

    def get_result_text(self):
        """Get the result message text"""
        return self.find(*self.RESULT).text

