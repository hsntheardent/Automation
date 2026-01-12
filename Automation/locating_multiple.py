from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import random
from webdriver_manager.chrome import ChromeDriverManager

options = Options()
options.add_argument("--start-maximized")  # full screen
options.add_argument("--disable-blink-features=AutomationControlled")  # bot warning hide
options.add_argument(
    "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/143.0.7499.170 Safari/537.36"
)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

query = "laptop"

for i in range(1, 4):
    driver.get(f"https://www.amazon.com/s?k={query}&page={i}&crid=150Y3J0GDP0YR&sprefix=lapt%2Caps%2C349&ref=nb_sb_noss_2")
    
    scroll_positions = [300, 600, 900]  # only a few scrolls
    for pos in scroll_positions:
        driver.execute_script(f"window.scrollTo(0, {pos});")
        time.sleep(random.uniform(0.5, 1.5))

    time.sleep(random.uniform(2, 3))
    
    elems = driver.find_elements(By.CLASS_NAME, "puis-card-container")
    print(f"Page {i}: {len(elems)} items found")
    
    for elem in elems:  
        print(elem.text)
        print("-"*50)
        time.sleep(random.uniform(0.5, 1.2)) 
    
    time.sleep(random.uniform(2, 4))

driver.quit()
