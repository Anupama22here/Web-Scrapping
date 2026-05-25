# IPL Tata 2022 Auction Scraper

Scrapes team and player auction data from the IPL 2022 auction page using Python, `requests`, and `BeautifulSoup`. Results are saved to a CSV file.

---

## How It Works

The script sends an HTTP GET request to `https://www.iplt20.com/auction/2022` with browser-like headers to avoid bot detection. BeautifulSoup then parses the raw HTML response.

### What the Script Did

```python
tables = soup.find_all("table")

for i, table in enumerate(tables):
    rows = parse_table(table)
```

It grabbed every single `<table>` tag on the page without knowing what was inside. No specific class names, no IDs, no inspecting first.

### Why That Works for Tables

HTML tables always follow the same universal structure regardless of the website:

```
<table>
  <thead>
    <tr>
      <th>...</th>   <- always the header
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>...</td>   <- always the data
    </tr>
  </tbody>
</table>
```

Every website that uses `<table>` follows this pattern. So the script did not need to inspect anything — it just trusted that structure and looped through all tables blindly.

### HTML Tags Used

| Tag | Role | How it is used |
|-----|------|----------------|
| `<table>` | Container | `soup.find_all("table")` finds all tables on the page |
| `<th>` | Column header | `table.select("tr:first-child th")` extracts column names |
| `<thead>` | Header section | Fallback if `<th>` not in first row |
| `<tbody>` | Data section | `table.select("tbody tr")` iterates over data rows |
| `<tr>` | Table row | Each `<tr>` inside `<tbody>` becomes one record |
| `<td>` | Table cell | `tr.find_all("td")` extracts all cell values per row |

### Parsing Logic

```
<table>
    <thead>
        <tr>
            <th>SR. NO.</th>       <- column name
            <th>TEAM</th>          <- column name
            <th>FUNDS REMAINING</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>1</td>             <- value
            <td>Chennai Super Kings</td>
            <td>2,95,00,000</td>
        </tr>
    </tbody>
</table>
```

Headers from `<th>` and values from `<td>` are paired using `zip()` to produce a dictionary per row:

```python
{
    "SR. NO."         : "1",
    "TEAM"            : "Chennai Super Kings",
    "FUNDS REMAINING" : "2,95,00,000"
}
```

All dictionaries are collected into a list and written to CSV.

---

## Notes

- The IPL website renders some player data using JavaScript. If the scraper returns no data, the content may not be present in the static HTML.
- In that case, use Selenium or Playwright to render the page before parsing:

```python
from selenium import webdriver
import time
from bs4 import BeautifulSoup

driver = webdriver.Chrome()
driver.get("https://www.iplt20.com/auction/2022")
time.sleep(5)
html = driver.page_source
soup = BeautifulSoup(html, "html.parser")
```

---

## License

MIT