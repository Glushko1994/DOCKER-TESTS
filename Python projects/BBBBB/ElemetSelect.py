
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ElementSelect:
    def __init__(self,browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, 10)

    def second(self):
        second_click = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='text' and text()='Radio Button']")))
        second_click.click()

    def third(self):
        third_click = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//label[text()='Yes']")))
        third_click.click()

    def assert_yes(self,):
        result_element = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//p[@class='mt-3']")))
        assert "You have selected Yes" in result_element.text
