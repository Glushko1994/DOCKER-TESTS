from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import pytest

@pytest.fixture()
def driver():
    browser = webdriver.Chrome()
    return browser


def test_sale(driver):
    driver.get('https://habr.com/ru/articles/906152/')
    title = driver.find_element(By.CSS_SELECTOR, "[data-test-id='articleLabels']")
    assert title is not None



def test_new(driver):
    driver.get('https://habr.com/ru/articles/906152/')
    element = driver.find_element(By.CLASS_NAME, "tm-article-labels")
    assert element is not None