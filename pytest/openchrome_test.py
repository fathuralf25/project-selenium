import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def openchrome_test(browser):
    browser.get("https://www.google.com")

    # search_box = browser.find_element(By.XPATH, '//*[@id="APjFqb"]')
    # search_box.send_keys("Robot Framework")
    # search_box.send_keys(Keys.RETURN)

    # WebDriverWait(browser, 10).until(
    #     EC.presence_of_element_located((By.CLASS_NAME, '//*[@id="gsr"]'))
    # )
    # assert "Robot Framework" in browser.page_source