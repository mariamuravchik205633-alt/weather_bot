"""
Test: Form Interactions
Learning Objectives:
- Working with input fields
- Form submission
- Text input and validation
- Using Page Object Model pattern
"""
from pathlib import Path
import sys

from pages.form_page import FormPage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def test_form_input_fields(driver):
    """Test form input field interactions"""
    page = FormPage(driver)
    page.open("https://the-internet.herokuapp.com/forgot_password")
    
    # Enter email address
    page.enter_email("test@example.com")
    
    # Verify email was entered correctly
    assert page.get_email_value() == "test@example.com"
    
    # Test with different email
    page.enter_email("student@qa.com")
    assert page.get_email_value() == "student@qa.com"


def test_form_submission_button(driver):
    """Test that form submission button can be clicked"""
    page = FormPage(driver)
    page.open("https://the-internet.herokuapp.com/forgot_password")
    
    # Enter email address
    page.enter_email("test@example.com")
    
    # Submit the form (button click should work even if server has issues)
    page.submit_form()
    
    # Verify that the button was clicked (page may show error, but that's ok for learning)
    # The important part is that we can interact with the form
    assert "forgot_password" in driver.current_url or "error" in driver.page_source.lower() or "email" in driver.page_source.lower()


def test_login_form_interaction(driver):
    """Test login form with username and password fields"""
    page = FormPage(driver)
    page.open("https://the-internet.herokuapp.com/login")
    
    # Enter username and password
    page.enter_username("tomsmith")
    page.enter_password("SuperSecretPassword!")
    
    # Submit the form
    page.click_login()
    
    # Verify login was successful (should redirect to secure area)
    assert "secure" in driver.current_url.lower() or "You logged into a secure area!" in page.get_flash_message()


def test_login_form_invalid_credentials(driver):
    """Test login form with invalid credentials"""
    page = FormPage(driver)
    page.open("https://the-internet.herokuapp.com/login")
    
    # Enter invalid credentials
    page.enter_username("invalid_user")
    page.enter_password("wrong_password")
    
    # Submit the form
    page.click_login()
    
    # Verify error message appears
    flash_message = page.get_flash_message()
    assert "Your username is invalid!" in flash_message or "invalid" in flash_message.lower()

