from pathlib import Path
import sys

from pages.iframe_page import IframePage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



def test_iframe_edit(driver):
    page = IframePage(driver)
    page.open("https://the-internet.herokuapp.com/iframe")

    page.write_text("Hello iframe!")
    # Check the text in the iframe, not the main page source
    assert "Hello iframe!" in page.get_text()
