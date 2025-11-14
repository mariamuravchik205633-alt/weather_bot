from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class FormPage(BasePage):
    """Page Object for form interactions - demonstrates input fields and form submission"""
    # For forgot password form
    EMAIL_INPUT = (By.ID, "email")
    SUBMIT_BUTTON = (By.ID, "form_submit")
    SUCCESS_MESSAGE = (By.ID, "content")
    
    # For login form (alternative)
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")

    def enter_email(self, email):
        """Enter email in the email input field"""
        self.type(*self.EMAIL_INPUT, email)

    def submit_form(self):
        """Click the submit button"""
        self.click(*self.SUBMIT_BUTTON)

    def get_success_message(self):
        """Get the success message text"""
        return self.find(*self.SUCCESS_MESSAGE).text
    
    def get_email_value(self):
        """Get the current value of the email input field"""
        return self.find(*self.EMAIL_INPUT).get_attribute("value")
    
    # Login form methods
    def enter_username(self, username):
        """Enter username in the username input field"""
        self.type(*self.USERNAME_INPUT, username)
    
    def enter_password(self, password):
        """Enter password in the password input field"""
        self.type(*self.PASSWORD_INPUT, password)
    
    def click_login(self):
        """Click the login button"""
        self.click(*self.LOGIN_BUTTON)
    
    def get_flash_message(self):
        """Get the flash message text (for login form)"""
        return self.find(*self.FLASH_MESSAGE).text

