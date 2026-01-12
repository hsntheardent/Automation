from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import random
from webdriver_manager.chrome import ChromeDriverManager

options = Options()
options.add_argument("--start-maximized")  # full screen
options.add_argument("--disable-blink-features=AutomationControlled") 
options.add_argument(
    "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/143.0.7499.170 Safari/537.36"
)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

query = "laptop"
file = 0
for i in range(1, 5):
    driver.get(f"https://www.amazon.com/s?k={query}&page={i}&crid=150Y3J0GDP0YR&sprefix=lapt%2Caps%2C349&ref=nb_sb_noss_2")

    elems = driver.find_elements(By.CLASS_NAME, "puis-card-container")
    print(f"Page {i}: {len(elems)} items found")
    
    for elem in elems: 
        d  = elem.get_attribute("outerHTML")
        with open(f"data/{query}_{file}.html", "w" , encoding="utf-8") as f:
            f.write(d)
            file +=1
        
        time.sleep(random.uniform(0.5, 1.2))  
    time.sleep(random.uniform(2, 4))

driver.quit() 
