from bs4 import BeautifulSoup
import requests

url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets"
#user-agent
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Accept": "text/html,application/xhtml+xml",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://google.com"
}

response = requests.get(url, headers=headers)

print(response.status_code)
#print(response.text)

#builds tree like structure of the html o that links and other elements can be accessed easily
soup = BeautifulSoup(response.text, "html.parser")
#print(soup.prettify())

#print(soup.find_all("h4"))
p=soup.find("h4",{"class":"price float-end card-title pull-right"})
print(p.text) #returns the price of the element