import requests
import pandas as pd
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Accept": "text/html,application/xhtml+xml",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://google.com"
}

url = "https://www.oneindia.com/coronavirus-affected-cities-districts-in-india.html"
response = requests.get(url, headers=headers)
print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", {"class": "corona-cases-table"})
# first header row only
header_row = table.find("tr")
headers = header_row.find_all("th")
table_headers = [h.text.strip() for h in headers]
#print(table_headers)

# dataframe
df = pd.DataFrame(columns=table_headers)

rows = table.find_all("tr")
for row in rows[1:]:
    # skip district heading row
    if "corona-district-heading" in row.get("class", []):
        continue
    cols = row.find_all("td")
    if not cols:
        continue
    data = [col.text.strip() for col in cols]
    # make row length equal to header length
    if len(data) < len(table_headers):
        data.extend([""] * (len(table_headers) - len(data)))
    elif len(data) > len(table_headers):
        data = data[:len(table_headers)]
    df.loc[len(df)] = data

print(df)