
from pages.base_page import BasePage


class StoragePage(BasePage):
    """Page Object for working with cookies and localStorage"""
    
    def get_all_cookies(self):
        """Get all cookies as a dictionary"""
        cookies = self.driver.get_cookies()
        return {cookie['name']: cookie['value'] for cookie in cookies}

    def get_cookie(self, name):
        """Get a specific cookie by name"""
        return self.driver.get_cookie(name)

    def add_cookie(self, name, value):
        """Add a cookie"""
        self.driver.add_cookie({'name': name, 'value': value})

    def delete_cookie(self, name):
        """Delete a cookie by name"""
        self.driver.delete_cookie(name)

    def delete_all_cookies(self):
        """Delete all cookies"""
        self.driver.delete_all_cookies()

    def get_local_storage_item(self, key):
        """Get an item from localStorage"""
        return self.driver.execute_script(f"return localStorage.getItem('{key}');")

    def set_local_storage_item(self, key, value):
        """Set an item in localStorage"""
        self.driver.execute_script(f"localStorage.setItem('{key}', '{value}');")

    def remove_local_storage_item(self, key):
        """Remove an item from localStorage"""
        self.driver.execute_script(f"localStorage.removeItem('{key}');")

    def clear_local_storage(self):
        """Clear all localStorage"""
        self.driver.execute_script("localStorage.clear();")

    def get_all_local_storage(self):
        """Get all localStorage items as a dictionary"""
        return self.driver.execute_script("""
            var items = {};
            for (var i = 0; i < localStorage.length; i++) {
                var key = localStorage.key(i);
                items[key] = localStorage.getItem(key);
            }
            return items;
        """)

    def get_session_storage_item(self, key):
        """Get an item from sessionStorage"""
        return self.driver.execute_script(f"return sessionStorage.getItem('{key}');")

    def set_session_storage_item(self, key, value):
        """Set an item in sessionStorage"""
        self.driver.execute_script(f"sessionStorage.setItem('{key}', '{value}');")

