from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

driver = webdriver.Chrome()

driver.maximize_window()
driver.get("https://www.google.com")

# Google search box
search = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "q"))
)

search.send_keys("Ajio Women's Shoes")
search.send_keys(Keys.ENTER)

# Click Ajio result
result = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//a[@class='zReHs']")
    )
)

result.click()

# height = driver.execute_script("return document.body.scrollHeight")

# while True:
#     driver.execute_script(f"window.scrollTo(0, {height});")
#     time.sleep(2)
#     new_height = driver.execute_script("return document.body.scrollHeight")
#     if height == new_height:
#         break
#     height = new_height
# print("Scrolling completed")

# Limited scrolling
for i in range(3):
    driver.execute_script("window.scrollBy(0,1000)")
    time.sleep(2)

print("Limited scrolling completed")

# Product containers
product_contianer = driver.find_elements(By.XPATH, "//div[@class='contentHolder']")

filtered_products = []

for product in product_contianer:

    try:
        brand = product.find_element(By.XPATH, ".//div[@class='brand']").text.strip()
    except:
        brand = "N/A"

    try:
        name = product.find_element(By.XPATH, ".//div[@class='nameCls']").text.strip()
    except:
        name = "N/A"

    try:
        price = product.find_element(By.XPATH, ".//span[@class='price  ']").text.strip()
    except:
        price = "N/A"

    try:
        rating = product.find_element(By.XPATH, ".//div[@class='_1gIWf']").text.strip()
    except:
        rating = "No Rating"

    filtered_products.append({
        "brand": brand,
        "name": name,
        "price": price,
        "rating": rating
    })

# Print output
for item in filtered_products:
    print(item)

# Save to CSV
df = pd.DataFrame(filtered_products)
df.to_csv("ajio_womens_shoes.csv", index=False)

print("CSV file saved successfully")

input("Press Enter to close browser...")
driver.quit()