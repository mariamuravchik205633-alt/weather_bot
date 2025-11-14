from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class IframePage(BasePage):
    IFRAME = (By.ID, "mce_0_ifr")
    TEXTBOX = (By.ID, "tinymce")

    def write_text(self, text):
        iframe = self.find(*self.IFRAME)
        self.driver.switch_to.frame(iframe)
        box = self.find(*self.TEXTBOX)
        
        # For contenteditable elements (TinyMCE), use JavaScript to set text
        # This is the most reliable method for TinyMCE editors
        self.driver.execute_script("arguments[0].innerHTML = arguments[1];", box, text)
        # Trigger input event so TinyMCE recognizes the change
        self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", box)
        self.driver.switch_to.default_content()
    
    def get_text(self):
        """Get the text content from the iframe"""
        iframe = self.find(*self.IFRAME)
        self.driver.switch_to.frame(iframe)
        box = self.find(*self.TEXTBOX)
        text = box.text
        self.driver.switch_to.default_content()
        return text
