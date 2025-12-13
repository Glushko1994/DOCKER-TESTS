
from pages.HomePage import HomePage
from pages.ElemetSelect import ElementSelect

def test_browser(browser):
    home_page = HomePage(browser)
    home_page.open()
    home_page.first()
    element_select = ElementSelect(browser)
    element_select.second()
    element_select.third()
    element_select.assert_yes()



