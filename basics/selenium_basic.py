from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Maximize browser window
driver.maximize_window()

# Open website
driver.get("https://www.tutorialsfreak.com")

# Wait for page to load
time.sleep(3)

# Find button using XPath
button = driver.find_element(
    By.XPATH,
    "/html/body/div/div/div/section[1]/div/div[1]/div/div/div/div[2]/button"
)

# Scroll to button
driver.execute_script("arguments[0].scrollIntoView();", button)

# Small wait
time.sleep(1)

# Click using JavaScript
driver.execute_script("arguments[0].click();", button)

print("Button clicked successfully")

input("Press Enter to close browser...")

# Close browser
driver.quit()