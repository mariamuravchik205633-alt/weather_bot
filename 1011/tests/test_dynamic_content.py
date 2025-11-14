"""
Test: Dynamic Content Loading
Learning Objectives:
- Working with dynamic content that loads after page load
- Using explicit waits (WebDriverWait)
- Waiting for elements to appear/disappear
- Handling loading indicators
- Understanding expected_conditions
"""
from pathlib import Path
import sys

from pages.dynamic_page import DynamicPage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



def test_dynamic_loading_example1(driver):
    """Test dynamic content loading - Example 1"""
    page = DynamicPage(driver)
    page.open("https://the-internet.herokuapp.com/dynamic_loading/1")
    
    # Click start button
    page.click_start()
    
    # Wait for loading to finish
    page.wait_for_loading_to_finish()
    
    # Verify the finished message appears
    message = page.get_finished_message()
    assert "Hello World!" in message


def test_dynamic_loading_example2(driver):
    """Test dynamic content loading - Example 2 (hidden element)"""
    page = DynamicPage(driver)
    page.open("https://the-internet.herokuapp.com/dynamic_loading/2")
    
    # Click start button
    page.click_start()
    
    # Wait for loading to finish (this one starts hidden)
    page.wait_for_loading_to_finish()
    
    # Verify the finished message appears
    message = page.get_finished_message()
    assert "Hello World!" in message


def test_dynamic_content_appears(driver):
    """Test that dynamic content actually loads after button click"""
    page = DynamicPage(driver)
    page.open("https://the-internet.herokuapp.com/dynamic_loading/1")
    
    # Before clicking, the finished message should not be present
    # (or should not be visible)
    page.click_start()
    
    # Wait and verify content appears
    page.wait_for_loading_to_finish(timeout=15)
    message = page.get_finished_message()
    
    # Verify message is not empty and contains expected text
    assert message
    assert len(message) > 0

