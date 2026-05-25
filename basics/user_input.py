from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
# driver.get("https://www.google.com")

# # Maximize window
# driver.maximize_window()
# time.sleep(2)

# # Find search box
# search = driver.find_element(By.NAME, "q")
# search.send_keys("Hello World")
# search.send_keys(Keys.ENTER)

# input("Press Enter to close browser...")
# driver.quit()

driver.get("https://www.wscubetech.com/")
time.sleep(3)
button = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/header[1]/div/div/div[2]/button")))
button.click()

# Step 2: Wait for phone input using XPath
ph = wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//input[@type='tel' and @placeholder='Enter your mobile number']")
))
ph.clear()
ph.send_keys("1111112221")
ph.send_keys(Keys.ENTER)

input("Press Enter to close browser...")
driver.quit()