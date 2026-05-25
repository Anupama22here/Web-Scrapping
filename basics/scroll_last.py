from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.service import Service
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com/search?sca_esv=314ebde8ccf17184&sxsrf=ANbL-n44DTanihudP1s9aS4Z05peNF9oaQ:1779704355156&udm=2&fbs=ADc_l-aN0CWEZBOHjofHoaMMDiKpmAsnXCN5UBx17opt8eaTX5ijYCyJdSZFM4mewRGuivbKirXDuh5UVpdpaw-YxGq0aFW8FJx7QFgKAu9Mp8JGui5wyswVm9VUGkWCgmf6W3MJiTGjpgrzpwkp07_ARyPJ55yt1km7DvhSymmxIjjkLvYazZXbgc08Og7cZQlzolVN9K1TS43t7iz-cXw4pOs6uWb62A&q=wscube+tech&sa=X&ved=2ahUKEwinvpOvm9SUAxV9V2wGHeHUD5MQtKgLegQIFRAB&biw=1189&bih=812&dpr=2")
time.sleep(3)
height = driver.execute_script("return document.body.scrollHeight")
#print(height)
while True:
    driver.execute_script(f"window.scrollTo(0, document.body.scrollHeight);")
