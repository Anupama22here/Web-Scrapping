import requests
from bs4 import BeautifulSoup
import pandas as pd

Names, Prices, Desc, Reviews = [], [], [], []

for page in range(1, 21):
    url = (
        f"https://www.flipkart.com/search?q=mobile%20under%2050000"
        f"&otracker=search&marketplace=FLIPKART&as-show=on&as=off&page={page}"
    )
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://google.com",
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    box = soup.find("div", {"class": "QSCKDh dLgFEE"})

    if box is None:
        print(f"Page {page}: container not found, skipping.")
        continue

    # Collect all four fields per page into temp lists
    names   = [el.text for el in box.find_all("div", {"class": "RG5Slk"})]
    prices  = [el.text for el in box.find_all("div", {"class": "hZ3P6w DeU9vF"})]
    descs   = [el.text for el in box.find_all("ul",  {"class": "HwRTzP"})]
    reviews = [el.text for el in box.find_all("div", {"class": "MKiFS6"})]

    # Pad every list to the same length (max items found on this page)
    page_count = max(len(names), len(prices), len(descs), len(reviews))
    names   += ["N/A"] * (page_count - len(names))
    prices  += ["N/A"] * (page_count - len(prices))
    descs   += ["N/A"] * (page_count - len(descs))
    reviews += ["N/A"] * (page_count - len(reviews))

    Names.extend(names)
    Prices.extend(prices)
    Desc.extend(descs)
    Reviews.extend(reviews)

df = pd.DataFrame({
    "Product Name":        Names,
    "Product Prices":      Prices,
    "Product Description": Desc,
    "Product Reviews":     Reviews,
})
print(df)
df.to_csv("flipkart_mobile_under_50000.csv", index=False)