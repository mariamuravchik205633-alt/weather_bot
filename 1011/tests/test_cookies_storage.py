"""
Test: Cookies and LocalStorage
Learning Objectives:
- Working with browser cookies
- Managing localStorage and sessionStorage
- Setting and getting storage values
- Clearing storage data
"""
from pathlib import Path
import sys

from pages.storage_page import StoragePage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



def test_cookie_operations(driver):
    """Test adding, getting, and deleting cookies"""
    page = StoragePage(driver)
    page.open("https://the-internet.herokuapp.com")
    
    # Add a cookie
    cookie_name = "test_cookie"
    cookie_value = "test_value_123"
    page.add_cookie(cookie_name, cookie_value)
    
    # Get the cookie back
    cookie = page.get_cookie(cookie_name)
    assert cookie is not None
    assert cookie['value'] == cookie_value
    
    # Delete the cookie
    page.delete_cookie(cookie_name)
    
    # Verify cookie is deleted
    deleted_cookie = page.get_cookie(cookie_name)
    assert deleted_cookie is None


def test_local_storage_operations(driver):
    """Test localStorage set, get, and remove operations"""
    page = StoragePage(driver)
    page.open("https://the-internet.herokuapp.com")
    
    # Set a localStorage item
    key = "test_key"
    value = "test_value"
    page.set_local_storage_item(key, value)
    
    # Get the item back
    retrieved_value = page.get_local_storage_item(key)
    assert retrieved_value == value
    
    # Remove the item
    page.remove_local_storage_item(key)
    
    # Verify item is removed
    removed_value = page.get_local_storage_item(key)
    assert removed_value is None


def test_session_storage_operations(driver):
    """Test sessionStorage operations"""
    page = StoragePage(driver)
    page.open("https://the-internet.herokuapp.com")
    
    # Set a sessionStorage item
    key = "session_key"
    value = "session_value"
    page.set_session_storage_item(key, value)
    
    # Get the item back
    retrieved_value = page.get_session_storage_item(key)
    assert retrieved_value == value


def test_get_all_cookies(driver):
    """Test getting all cookies"""
    page = StoragePage(driver)
    page.open("https://the-internet.herokuapp.com")
    
    # Get all cookies
    all_cookies = page.get_all_cookies()
    
    # Verify we got a dictionary
    assert isinstance(all_cookies, dict)
    
    # Add a test cookie
    page.add_cookie("test_cookie_2", "test_value_2")
    
    # Verify it's in all cookies
    updated_cookies = page.get_all_cookies()
    assert "test_cookie_2" in updated_cookies
    assert updated_cookies["test_cookie_2"] == "test_value_2"


def test_clear_storage(driver):
    """Test clearing localStorage and cookies"""
    page = StoragePage(driver)
    page.open("https://the-internet.herokuapp.com")
    
    # Add some items
    page.set_local_storage_item("item1", "value1")
    page.set_local_storage_item("item2", "value2")
    page.add_cookie("cookie1", "value1")
    
    # Clear localStorage
    page.clear_local_storage()
    
    # Verify localStorage is empty
    all_storage = page.get_all_local_storage()
    assert len(all_storage) == 0
    
    # Clear cookies
    page.delete_all_cookies()
    
    # Verify cookies are cleared (or at least our test cookie)
    cookie = page.get_cookie("cookie1")
    assert cookie is None

