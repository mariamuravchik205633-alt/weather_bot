from pages.buttons_page import ButtonsPage


def test_buttons_actions(driver):
    page = ButtonsPage(driver)
    page.open("https://demoqa.com/buttons")

    page.double_click()
    assert "You have done a double click" in driver.page_source

    page.right_click()
    assert "You have done a right click" in driver.page_source
