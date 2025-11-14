"""
Test: Checkbox Interactions
Learning Objectives:
- Working with checkbox elements
- Checking checkbox state (is_selected())
- Toggling checkboxes
- Verifying checkbox states
"""
from pathlib import Path
import sys

from pages.checkbox_page import CheckboxPage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def test_checkbox_toggle(driver):
    """Test toggling checkboxes on and off"""
    page = CheckboxPage(driver)
    page.open("https://the-internet.herokuapp.com/checkboxes")
    
    # Get initial state of checkbox 1
    initial_state_1 = page.is_checkbox_checked(1)
    
    # Toggle checkbox 1
    page.toggle_checkbox(1)
    
    # Verify state changed
    new_state_1 = page.is_checkbox_checked(1)
    assert new_state_1 != initial_state_1, "Checkbox state should have changed"


def test_checkbox_initial_states(driver):
    """Test initial checkbox states on page load"""
    page = CheckboxPage(driver)
    page.open("https://the-internet.herokuapp.com/checkboxes")
    
    # Check initial states (checkbox 1 is usually unchecked, checkbox 2 is checked)
    state_1 = page.is_checkbox_checked(1)
    state_2 = page.is_checkbox_checked(2)
    
    # Verify at least one checkbox exists and has a state
    assert isinstance(state_1, bool), "Checkbox 1 should have a boolean state"
    assert isinstance(state_2, bool), "Checkbox 2 should have a boolean state"


def test_checkbox_multiple_toggles(driver):
    """Test toggling checkboxes multiple times"""
    page = CheckboxPage(driver)
    page.open("https://the-internet.herokuapp.com/checkboxes")
    
    # Toggle checkbox 2 multiple times
    initial_state = page.is_checkbox_checked(2)
    
    # Toggle off
    page.toggle_checkbox(2)
    assert page.is_checkbox_checked(2) != initial_state
    
    # Toggle back on
    page.toggle_checkbox(2)
    assert page.is_checkbox_checked(2) == initial_state

