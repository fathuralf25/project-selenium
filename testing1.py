from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://google.com")
driver.maximize_window()
title = driver.title
print(title)
assert "Google" in title
driver.find_element(By.XPATH, "//textarea[@id='APjFqb']").send_keys("SELENIUM")