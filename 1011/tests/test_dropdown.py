"""
Test: Dropdown/Select Elements
Learning Objectives:
- Working with <select> dropdown elements
- Selecting options by value, text, and index
- Using Selenium's Select class
- Verifying selected options
"""
from pathlib import Path
import sys

from pages.dropdown_page import DropdownPage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



def test_dropdown_select_by_value(driver):
    """Test selecting dropdown option by value"""
    page = DropdownPage(driver)
    page.open("https://the-internet.herokuapp.com/dropdown")
    
    # Select option by value
    page.select_option_by_value("1")
    
    # Verify the correct option is selected
    selected_text = page.get_selected_option_text()
    assert "Option 1" in selected_text


def test_dropdown_select_by_text(driver):
    """Test selecting dropdown option by visible text"""
    page = DropdownPage(driver)
    page.open("https://the-internet.herokuapp.com/dropdown")
    
    # Select option by visible text
    page.select_option_by_text("Option 2")
    
    # Verify the correct option is selected
    selected_text = page.get_selected_option_text()
    assert "Option 2" in selected_text


def test_dropdown_all_options(driver):
    """Test that dropdown has expected options"""
    page = DropdownPage(driver)
    page.open("https://the-internet.herokuapp.com/dropdown")
    
    # Test selecting both options
    page.select_option_by_value("1")
    assert "Option 1" in page.get_selected_option_text()
    
    page.select_option_by_value("2")
    assert "Option 2" in page.get_selected_option_text()

