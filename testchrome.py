from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome() 
driver.get("https://google.com") 
driver.maximize_window()
search_box = driver.find_element(By.XPATH, '//*[@id="APjFqb"]')  
search_box.send_keys("Selenium Python") 
search_box.submit()