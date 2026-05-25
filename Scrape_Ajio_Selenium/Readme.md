# AJIO Women’s Shoes Scraper using Selenium

## Overview
This project is a web scraping script built using Python and Selenium that automatically:

- Opens Google
- Searches for **"Ajio Women's Shoes"**
- Opens the AJIO search result
- Scrolls through the products
- Extracts:
  - Brand Name
  - Product Name
  - Price
  - Rating
- Saves the scraped data into a CSV file

---

# Technologies Used

- Python
- Selenium
- Pandas
- ChromeDriver

---

# Project Structure

```bash
Scrape_Ajio_Selenium/
│
├── main.py
├── ajio_womens_shoes.csv
└── README.md
```

---

# Features

- Automated Google search navigation
- Dynamic website handling using Selenium
- Limited scrolling for faster scraping
- Product data extraction
- CSV export support
- Exception handling for missing fields

---

# Installation

## 1. Clone Repository

```bash
git clone <your-github-repo-link>
```

---

## 2. Navigate to Project Folder

```bash
cd Scrape_Ajio_Selenium
```

---

## 3. Create Virtual Environment

### Mac/Linux

```bash
python3 -m venv venv
```

### Windows

```bash
python -m venv venv
```

---

## 4. Activate Virtual Environment

### Mac/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 5. Install Dependencies

```bash
pip install selenium pandas
```

---

# ChromeDriver Setup

Make sure:
- Google Chrome is installed
- ChromeDriver version matches your Chrome browser version

Download ChromeDriver from:

```text
https://chromedriver.chromium.org/downloads
```

Place it in:
- project folder
OR
- system PATH

---

# How It Works

## Step 1
Open Google homepage.

## Step 2
Search for:

```text
Ajio Women's Shoes
```

## Step 3
Click AJIO search result automatically.

## Step 4
Scroll down multiple times to load products.

## Step 5
Extract product details:
- Brand
- Name
- Price
- Rating

## Step 6
Save results into:

```text
ajio_womens_shoes.csv
```

---

# Output Example

| Brand | Name | Price | Rating |
|---|---|---|---|
| Puma | Running Shoes | ₹1499 | 4.3 |
| Nike | Sports Shoes | ₹2999 | 4.5 |

---

# CSV Output

Generated CSV file:

```text
ajio_womens_shoes.csv
```

---

# Key Selenium Concepts Used

## WebDriverWait

Used for dynamic element loading.

```python
WebDriverWait(driver, 10)
```

---

## XPath

Used for locating webpage elements.

Example:

```python
//div[@class='brand']
```

---

## Relative XPath

Used inside product containers:

```python
.//div[@class='brand']
```

---

## JavaScript Scrolling

```python
driver.execute_script("window.scrollBy(0,1000)")
```

---

# Learning Outcomes

Through this project, I learned:

- Selenium automation
- Dynamic web scraping
- XPath handling
- Explicit waits
- Handling exceptions
- Data extraction and CSV export

---

# License

This project is for educational purposes only.