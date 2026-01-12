from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random
from webdriver_manager.chrome import ChromeDriverManager

# Chrome options 
options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument(
    "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/143.0.7499.170 Safari/537.36"
)

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()), 
    options=options
)

wait = WebDriverWait(driver, 20)

query = "laptop"
driver.get(f"https://www.amazon.com/s?k={query}")

try:
    cards = wait.until(
        EC.presence_of_all_elements_located(
            (By.CLASS_NAME, "puis-card-container")
        )
    )

    for card in cards[:5]:
        print(card.text)
        print("-"*50)
except:
    print("⚠️ No elements with class 'puis-card-container' found. It may be dynamic or Amazon blocked bot.")

time.sleep(random.uniform(2,4))
driver.quit()
