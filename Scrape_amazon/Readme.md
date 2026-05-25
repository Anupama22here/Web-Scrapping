# Amazon Product Scraper (Without Selenium)

This project is a Python-based Amazon scraper that extracts product information from Amazon search result pages and individual product pages using:

- requests
- BeautifulSoup
- pandas

The scraper collects product details such as:

- Product Title
- Rating
- Price
- Delivery Information
- Manufacturer

and saves the data into a CSV file.

---

# Features

✅ Scrapes Amazon search result pages  
✅ Opens each individual product page  
✅ Extracts manufacturer details from product page  
✅ Saves data into CSV format  
✅ Uses only requests + BeautifulSoup (No Selenium)

---

# Technologies Used

- Python
- requests
- BeautifulSoup4
- pandas

---

# Installation

Install required libraries:

```bash
pip install requests pandas beautifulsoup4
```

---

# How It Works

## Step 1 — Open Amazon Search Page

The script sends a request to Amazon search results page:

```python
url = f"https://www.amazon.in/s?k=room+decor+under+10000&page={page}"
```

---

## Step 2 — Extract All Products

The scraper finds all product containers:

```python
boxes = soup.find_all("div", {"data-component-type":"s-search-result"})
```

---

## Step 3 — Extract Product Information

From each product listing, it extracts:

- title
- rating
- price
- delivery information

using BeautifulSoup tags.

---

## Step 4 — Open Individual Product Page

The scraper extracts the product link:

```python
product_link = "https://www.amazon.in" + t.get("href")
```

Then opens the product page using:

```python
product_response = requests.get(product_link, headers=headers)
```

---

## Step 5 — Extract Manufacturer

From the individual product page, it extracts:

```python
m = product_soup.find(
    "td",
    attrs={"class":"a-size-base prodDetAttrValue"}
)
```

---

## Step 6 — Save Data to CSV

All extracted data is stored in a pandas DataFrame and exported:

```python
df.to_csv("amazon_products.csv", index=False)
```

---

# Output

The script generates:

```bash
amazon_products.csv
```

Example columns:

| title | rating | price | delivery | manufacturer |
|------|------|------|------|------|

---

# Project Structure

```bash
Amazon-Scraper/
│
├── main.py
├── amazon_products.csv
└── README.md
```

---

# Important Notes

- Amazon may block repeated requests if scraping too fast.
- `time.sleep(2)` is used to reduce request frequency.
- Amazon HTML structure changes frequently, so tags/classes may need updates in future.

---

# Future Improvements

- Add proxy rotation
- Add user-agent rotation
- Add retry handling
- Extract more product details
- Multi-threaded scraping
- Store data in database

---

# Disclaimer

This project is for educational purposes only.

Please follow Amazon's Terms of Service and robots.txt policies before scraping at scale.