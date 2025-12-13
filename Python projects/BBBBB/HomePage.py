
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    def __init__(self,browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, 10)

    def open(self):
        self.browser.get('https://demoqa.com/')

    def first(self):
        first_click = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//h5[text()='Elements']")))
        self.browser.execute_script("arguments[0].click();", first_click)

