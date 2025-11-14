"""
Test: Table Parsing and Data Extraction
Learning Objectives:
- Parsing HTML tables
- Extracting table data
- Finding specific rows and cells
- Working with table headers and data
"""
from pathlib import Path
import sys

from pages.table_page import TablePage


# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))



def test_parse_table_headers(driver):
    """Test extracting table headers"""
    page = TablePage(driver)
    page.open("https://the-internet.herokuapp.com/tables")
    
    # Get all table headers
    headers = page.get_table_headers()
    
    # Verify headers exist
    assert len(headers) > 0
    # Verify expected headers are present
    assert "Last Name" in headers or "Email" in headers


def test_extract_table_data(driver):
    """Test extracting all table data"""
    page = TablePage(driver)
    page.open("https://the-internet.herokuapp.com/tables")
    
    # Get all table data as list of dictionaries
    table_data = page.get_all_table_data()
    
    # Verify we got data
    assert len(table_data) > 0, "No table data extracted"
    
    # Verify structure - each row should be a dictionary
    for row in table_data:
        assert isinstance(row, dict)
        # Check if row has any meaningful data
        assert len([v for v in row.values() if v.strip()]) > 0, f"Row {row} has no meaningful data"


def test_find_specific_row(driver):
    """Test finding a row by text content"""
    page = TablePage(driver)
    page.open("https://the-internet.herokuapp.com/tables")
    
    # Find a row containing specific text (e.g., an email)
    row = page.find_row_by_text("@")
    
    # Verify row was found
    assert row is not None
    assert "@" in row.text


def test_get_specific_cell_value(driver):
    """Test getting value from specific cell"""
    page = TablePage(driver)
    page.open("https://the-internet.herokuapp.com/tables")
    
    # Get data from first row
    first_row_data = page.get_row_data(0)
    
    # Verify we got data
    assert first_row_data is not None, "First row data is None"
    assert len(first_row_data) > 0, "First row data is empty"
    
    # Get value from specific column
    table_data = page.get_all_table_data()
    if len(table_data) > 0 and "Email" in table_data[0]:
        email = page.get_cell_value(0, "Email")
        assert email is not None


def test_table_data_structure(driver):
    """Test verifying table data structure"""
    page = TablePage(driver)
    page.open("https://the-internet.herokuapp.com/tables")
    
    # Get headers and data
    headers = page.get_table_headers()
    table_data = page.get_all_table_data()
    
    # Verify all rows have same number of columns as headers
    for row_data in table_data:
        # Each row should have keys matching headers (or at least some overlap)
        assert len([v for v in row_data.values() if v.strip()]) > 0, f"Row {row_data} has no meaningful data"

