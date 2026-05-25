import requests
import pandas as pd
from bs4 import BeautifulSoup
import time

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Accept": "text/html,application/xhtml+xml",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://google.com"
}

title = []
rating = []
price = []
delivery = []
manufacturer = []

for page in range(1, 2):
    url = f"https://www.amazon.in/s?k=room+decor+under+10000&page={page}"
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    boxes = soup.find_all("div", {"data-component-type":"s-search-result"})

    for box in boxes:

        # TITLE TAG
        t = box.find(
            "a",
            attrs={"class":"a-link-normal s-line-clamp-4 s-link-style a-text-normal"}
        )

        if t:
            title.append(t.text.strip())
            product_link = "https://www.amazon.in" + t.get("href")
            #print(product_link)

            # OPEN PRODUCT PAGE
            product_response = requests.get(product_link, headers=headers)
            product_soup = BeautifulSoup(product_response.text, "html.parser")

            # MANUFACTURER
            m = product_soup.find(
                "td",
                attrs={"class":"a-size-base prodDetAttrValue"}
            )

            if m:
                manufacturer.append(m.text.strip())
            else:
                manufacturer.append("N/A")

            time.sleep(2)

        else:
            title.append("N/A")
            manufacturer.append("N/A")

        # RATING
        r = box.find(
            "span",
            attrs={"class":"a-size-small a-color-base"}
        )

        if r:
            rating.append(r.text.strip())
        else:
            rating.append("N/A")

        # PRICE
        p = box.find(
            "span",
            attrs={"class":"a-price-whole"}
        )

        if p:
            price.append(p.text.strip())
        else:
            price.append("N/A")

        # DELIVERY
        d = box.find(
            "div",
            attrs={"class":"a-column a-span12"}
        )

        if d:
            delivery.append(d.text.strip())
        else:
            delivery.append("N/A")

df = pd.DataFrame({
    "title": title,
    "rating": rating,
    "price": price,
    "delivery": delivery,
    "manufacturer": manufacturer
})

df.to_csv("amazon_products.csv", index=False)
print(df)