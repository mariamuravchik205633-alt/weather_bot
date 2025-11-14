"""
Test: JavaScript Alert Interactions
Learning Objectives:
- Handling JavaScript alerts, confirms, and prompts
- Using Selenium's Alert class
- Accepting and dismissing alerts
- Sending text to prompt alerts
- Verifying alert interactions
"""
from pathlib import Path
import sys

from pages.alert_page import AlertPage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



def test_js_alert_accept(driver):
    """Test accepting a JavaScript alert"""
    page = AlertPage(driver)
    page.open("https://the-internet.herokuapp.com/javascript_alerts")
    
    # Click the alert button
    page.click_js_alert()
    
    # Accept the alert
    page.accept_alert()
    
    # Verify result message
    result = page.get_result_text()
    assert "You successfully clicked an alert" in result


def test_js_confirm_accept(driver):
    """Test accepting a JavaScript confirm dialog"""
    page = AlertPage(driver)
    page.open("https://the-internet.herokuapp.com/javascript_alerts")
    
    # Click the confirm button
    page.click_js_confirm()
    
    # Accept the confirm
    page.accept_alert()
    
    # Verify result message
    result = page.get_result_text()
    assert "You clicked: Ok" in result


def test_js_confirm_dismiss(driver):
    """Test dismissing a JavaScript confirm dialog"""
    page = AlertPage(driver)
    page.open("https://the-internet.herokuapp.com/javascript_alerts")
    
    # Click the confirm button
    page.click_js_confirm()
    
    # Dismiss the confirm
    page.dismiss_alert()
    
    # Verify result message
    result = page.get_result_text()
    assert "You clicked: Cancel" in result


def test_js_prompt_with_text(driver):
    """Test sending text to a JavaScript prompt"""
    page = AlertPage(driver)
    page.open("https://the-internet.herokuapp.com/javascript_alerts")
    
    test_text = "Hello Selenium!"
    
    # Click the prompt button
    page.click_js_prompt()
    
    # Send text and accept
    page.send_text_to_alert(test_text)
    
    # Verify result message contains the text we sent
    result = page.get_result_text()
    assert test_text in result

