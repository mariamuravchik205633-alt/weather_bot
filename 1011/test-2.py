from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/login")  # ← убраны пробелы!

# По ID
el_id = driver.find_element(By.ID, "username")
print("ID attr:", el_id.get_attribute("id"))  # ← "username"
print("Name attr:", el_id.get_attribute("name"))  # ← "username"
print("Type attr:", el_id.get_attribute("type"))  # ← "text"
print(
    "DOM placeholder:", el_id.get_dom_attribute("placeholder")
)  # ← "Username" (не None!)

# По CSS
el_css = driver.find_element(By.CSS_SELECTOR, "input#username")
print("CSS -> Name attr:", el_css.get_attribute("name"))  # ← "username"

# По XPath
el_xpath = driver.find_element(By.XPATH, "//input[@id='username']")
print("XPath -> Type attr:", el_xpath.get_attribute("type"))  # ← "text"

driver.quit()