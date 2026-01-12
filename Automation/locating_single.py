from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
driver_path = "/Users/organix-itm4/Downloads/chromedriver"

driver = webdriver.Chrome()
query = "laptop"
driver.get(f"https://www.amazon.com/s?k={query}&crid=150Y3J0GDP0YR&sprefix=lapt%2Caps%2C349&ref=nb_sb_noss_2")
elem = driver.find_element(By.CLASS_NAME, "puis-card-container")
print(elem.text)
# print(elem.get_attribute("outerHTML"))
time.sleep(6)
driver.close()    