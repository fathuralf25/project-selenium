from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/menu")
driver.maximize_window()
driver.implicitly_wait(50)

menu = driver.find_element(By.LINK_TEXT("Main Item 2"))

hover = ActionChains(driver).move_to_element(menu)

hover.perform()