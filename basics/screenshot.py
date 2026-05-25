from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.tutorialsfreak.com")
#full page screenshot
driver.save_screenshot("screenshot.png")

#element screenshot
element = driver.find_element(By.XPATH,"/html/body/div/div/div/section[1]/div/div[1]/div/div/div/div[3]/img").screenshot("element.png")