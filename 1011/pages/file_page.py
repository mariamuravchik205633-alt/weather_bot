from pathlib import Path
import time

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class FilePage(BasePage):
    """Page Object for file upload and download operations"""
    # File Upload
    FILE_INPUT = (By.ID, "file-upload")
    UPLOAD_BUTTON = (By.ID, "file-submit")
    UPLOAD_SUCCESS = (By.ID, "uploaded-files")
    
    # File Download
    DOWNLOAD_LINK = (By.CSS_SELECTOR, "a[href*='download']")

    def upload_file(self, file_path):
        """Upload a file by providing full path to the file"""
        # Find the file input element
        file_input = self.find(*self.FILE_INPUT)
        # Send the file path (absolute path is required)
        file_input.send_keys(file_path)
        # Click upload button
        self.click(*self.UPLOAD_BUTTON)

    def get_uploaded_filename(self):
        """Get the name of the uploaded file"""
        return self.find(*self.UPLOAD_SUCCESS).text

    def download_file(self, link_text=None):
        """Download a file by clicking download link"""
        if link_text:
            # Find link by text
            link = self.driver.find_element(By.LINK_TEXT, link_text)
        else:
            # Find first download link
            link = self.find(*self.DOWNLOAD_LINK)
        link.click()
        # Wait a bit for download to start
        time.sleep(2)

    def check_file_downloaded(self, filename, download_dir, timeout=10):
        """Check if file was downloaded to the specified directory"""
        file_path = Path(download_dir) / filename
        start_time = time.time()
        while time.time() - start_time < timeout:
            if file_path.exists():
                return True
            time.sleep(0.5)
        return False

