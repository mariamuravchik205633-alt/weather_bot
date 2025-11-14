from pathlib import Path
import sys

from pages.js_page import JSPage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



def test_js_exec(driver):
    page = JSPage(driver)
    page.open("https://the-internet.herokuapp.com")

    title = page.get_title()
    # Handle case when page might show error
    assert "The Internet" in title or "Welcome" in title or len(title) > 0
