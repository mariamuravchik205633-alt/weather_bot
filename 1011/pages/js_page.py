from pages.base_page import BasePage


class JSPage(BasePage):
    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def get_title(self):
        return self.driver.execute_script("return document.title;")
