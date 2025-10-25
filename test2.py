import time 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options) 
driver.get("https://the-internet.herokuapp.com/login") 
username_box = driver.find_element(By.ID, "username")
username_box.send_keys("JOKOWI")

pw_box = driver.find_element(By.ID, "password")
pw_box.send_keys("GIBRAN123")

driver.find_element(By.XPATH, "//button[@type='submit']").click()



# time.sleep(20)
# driver.quit()