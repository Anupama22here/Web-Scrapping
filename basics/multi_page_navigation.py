import requests
from bs4 import BeautifulSoup

for i in range(1,30):
    url = f"https://www.flipkart.com/search?q=mobile%20under%2050000&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={i}"    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://google.com"
    }
    response = requests.get(url, headers=headers)
    print(response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")
    #print(soup.prettify())

    #to get link of next page
    next_page = soup.find("a",{"class":"jgg0SZ"}).get("href")
    h="https://www.flipkart.com"+next_page
    print(h)
    url=h
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    #print(soup.prettify())

    #to get link of next page
    # while True:
    #     next_page = soup.find_all("a", {"class":"jgg0SZ"})[-1].get("href")
    #     if next_page:
    #         h="https://www.flipkart.com"+next_page
    #         print(h)
    #         url=h
    #         response = requests.get(url, headers=headers)
    #         soup = BeautifulSoup(response.text, "html.parser")
    #     else:
    #         break