from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TablePage(BasePage):
    """Page Object for parsing and interacting with HTML tables"""
    # Try multiple table selectors as the page might have different structure
    TABLE1 = (By.ID, "table1")
    TABLE2 = (By.ID, "table2")
    TABLE_ALL = (By.CSS_SELECTOR, "table[id*='table']")
    TABLE_ROWS1 = (By.CSS_SELECTOR, "#table1 tbody tr, table#table1 tbody tr")
    TABLE_ROWS2 = (By.CSS_SELECTOR, "#table2 tbody tr, table#table2 tbody tr")
    TABLE_HEADERS1 = (By.CSS_SELECTOR, "#table1 thead th, table#table1 thead th")
    TABLE_HEADERS2 = (By.CSS_SELECTOR, "#table2 thead th, table#table2 thead th")

    def get_table_headers(self):
        """Get all table header texts"""
        # Try multiple approaches to find headers
        # First, try table1
        headers = self.driver.find_elements(*self.TABLE_HEADERS1)
        if not headers:
            # Then try table2
            headers = self.driver.find_elements(*self.TABLE_HEADERS2)
        if not headers:
            # Fallback: get headers from any table on the page
            headers = self.driver.find_elements(By.CSS_SELECTOR, "table thead th, table tr:first-child th")
        if not headers:
            # Fallback: get first row cells if no thead exists
            first_rows = self.driver.find_elements(By.CSS_SELECTOR, "table tr:first-child")
            if first_rows:
                headers = first_rows[0].find_elements(By.TAG_NAME, "th")
            if not headers:
                # If no th elements, try first row td elements as headers
                first_rows = self.driver.find_elements(By.CSS_SELECTOR, "table tr:first-child")
                if first_rows:
                    headers = first_rows[0].find_elements(By.TAG_NAME, "td")
        return [header.text.strip() for header in headers if header.text.strip()]

    def get_table_rows(self):
        """Get all table rows as WebElements"""
        # Try multiple approaches to find table rows
        rows = self.driver.find_elements(*self.TABLE_ROWS1)
        if not rows:
            rows = self.driver.find_elements(*self.TABLE_ROWS2)
        if not rows:
            # Fallback: find rows from any table on the page
            rows = self.driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        if not rows:
            # Fallback: find all table rows without tbody
            rows = self.driver.find_elements(By.CSS_SELECTOR, "table tr")
            # Filter out header rows if needed
            filtered_rows = []
            for row in rows:
                # Skip rows that only contain header elements
                header_cells = row.find_elements(By.TAG_NAME, "th")
                data_cells = row.find_elements(By.TAG_NAME, "td")
                # Only add rows that have data cells or are not purely header rows
                if data_cells or len(header_cells) == 0:
                    filtered_rows.append(row)
            rows = filtered_rows
        return rows

    def get_row_data(self, row_index):
        """Get data from a specific row (0-indexed)"""
        rows = self.get_table_rows()
        if row_index >= len(rows) or row_index < 0:
            return []
        
        row = rows[row_index]
        cells = row.find_elements(By.TAG_NAME, "td")
        if len(cells) == 0:
            # If no td elements, try all cells (might include th)
            cells = row.find_elements(By.TAG_NAME, "th") or row.find_elements(By.TAG_NAME, "*[self::td or self::th]")
        
        return [cell.text for cell in cells if cell.text.strip()]

    def get_all_table_data(self):
        """Get all table data as a list of dictionaries"""
        headers = self.get_table_headers()
        rows = self.get_table_rows()
        
        table_data = []
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) == 0:
                # If no td elements, try all cells (might include th)
                cells = row.find_elements(By.TAG_NAME, "th") or row.find_elements(By.TAG_NAME, "*[self::td or self::th]")
            
            row_data = {}
            for i, cell in enumerate(cells):
                if i < len(headers):
                    row_data[headers[i]] = cell.text
                else:
                    # If more cells than headers, use index as key
                    row_data[f"column_{i}"] = cell.text
            # Only add row if it has some content
            if any(value.strip() for value in row_data.values()):
                table_data.append(row_data)
        
        return table_data

    def find_row_by_text(self, search_text):
        """Find a row containing specific text"""
        rows = self.get_table_rows()
        for row in rows:
            if search_text in row.text and row.text.strip():
                return row
        return None

    def get_cell_value(self, row_index, column_name):
        """Get value from specific cell by row index and column name"""
        table_data = self.get_all_table_data()
        if row_index < len(table_data):
            return table_data[row_index].get(column_name)
        return None

