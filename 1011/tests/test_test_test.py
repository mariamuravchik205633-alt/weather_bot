import pytest
from selenium.webdriver.common.by import By


def test_large_page_elements_count(driver):
    """Test that the large page loads exactly 50 elements"""
    # Переходим на страницу
    driver.get("https://the-internet.herokuapp.com/large")
    
    # Находим все элементы, которые должны быть на странице
    # На этой странице обычно есть элементы с классами или тегами, которые повторяются
    elements = driver.find_elements(By.CSS_SELECTOR, ".large-*")  # или другой селектор
    
    # Проверяем, что количество элементов равно 50
    assert len(elements) == 50, f"Expected 50 elements, but found {len(elements)}"


def test_large_page_specific_elements(driver):
    """Test specific elements on the large page"""
    driver.get("https://the-internet.herokuapp.com/large")
    
    # Альтернативный способ - ищем элементы по более конкретному селектору
    # Нужно изучить структуру страницы чтобы найти правильный селектор
    elements = driver.find_elements(By.XPATH, "//div[contains(@class, 'large-')]")
    
    assert len(elements) == 50, f"Expected 50 large elements, but found {len(elements)}"


def test_large_page_content(driver):
    """Test that page contains expected content"""
    driver.get("https://the-internet.herokuapp.com/large")
    
    # Проверяем заголовок страницы
    title = driver.find_element(By.TAG_NAME, "h3")
    assert "Large & Deep DOM" in title.text
    
    # Проверяем наличие описания
    description = driver.find_element(By.CLASS_NAME, "example")
    assert description.is_displayed()

def test_explore_large_page_structure(driver):
    """Explore the structure of large page to find correct selectors"""
    driver.get("https://the-internet.herokuapp.com/large")
    
    # Ищем все возможные элементы
    all_elements = driver.find_elements(By.CSS_SELECTOR, "*")
    print(f"Total elements on page: {len(all_elements)}")
    
    # Ищем элементы с классом содержащим 'large'
    large_elements = driver.find_elements(By.CSS_SELECTOR, "[class*='large']")
    print(f"Elements with 'large' in class: {len(large_elements)}")
    
    # Ищем по разным селекторам
    divs = driver.find_elements(By.TAG_NAME, "div")
    print(f"Div elements: {len(divs)}")
    
    spans = driver.find_elements(By.TAG_NAME, "span")
    print(f"Span elements: {len(spans)}")
    
    # Выводим структуру для анализа
    for i, element in enumerate(large_elements[:10]):  # первые 10 элементов
        print(f"Element {i}: {element.tag_name} - {element.get_attribute('class')}")
    
    def test_large_page_has_50_elements(driver):
    """Final test that verifies exactly 50 elements are loaded"""
    driver.get("https://the-internet.herokuapp.com/large")
    
    # После исследования страницы используем правильный селектор
    # Например, если элементы имеют классы вида 'large-1', 'large-2', etc.
    elements = driver.find_elements(By.CSS_SELECTOR, "[class^='large-']")
    
    # Проверяем количество
    assert len(elements) == 50, f"Expected 50 elements with class 'large-*', but found {len(elements)}"
    
    # Дополнительная проверка - что элементы пронумерованы от 1 до 50
    for i, element in enumerate(elements, 1):
        class_name = element.get_attribute('class')
        expected_class = f'large-{i}'
        assert expected_class in class_name, f"Element {i} has wrong class: {class_name}"
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    