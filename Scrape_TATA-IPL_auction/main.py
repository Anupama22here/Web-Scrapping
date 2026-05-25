import requests
from bs4 import BeautifulSoup
import csv
import time

URL = "https://www.iplt20.com/auction/2022"
OUTPUT_FILE = "ipl_auction_2022.csv"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.iplt20.com/",
}


def fetch_page(url):
    session = requests.Session()
    session.headers.update(HEADERS)
    print(f"Fetching: {url}")
    response = session.get(url, timeout=20)
    response.raise_for_status()
    return response.text


def parse_table(table):
    # Extract column names from <th> tags in the first <tr>
    headers = [th.get_text(strip=True) for th in table.select("tr:first-child th")]

    # If no <th> found in first row, try <thead> explicitly
    if not headers:
        headers = [th.get_text(strip=True) for th in table.select("thead th")]

    rows = []
    # Loop through every <tr> inside <tbody>
    for tr in table.select("tbody tr"):
        # Extract text from each <td> cell in this row
        cells = [td.get_text(strip=True) for td in tr.find_all("td")]
        if cells:
            if headers:
                # Pair headers with cell values using zip
                rows.append(dict(zip(headers, cells)))
            else:
                # No headers found, use generic column names
                rows.append({"col_" + str(i): v for i, v in enumerate(cells)})
    return rows

def scrape_all_tables(html):
    soup = BeautifulSoup(html, "html.parser")
    tables = soup.find_all("table")

    if not tables:
        print("No tables found on the page.")
        return []

    print(f"Found {len(tables)} table(s). Parsing all tables.\n")

    all_records = []
    for i, table in enumerate(tables):
        rows = parse_table(table)
        if rows:
            cols = list(rows[0].keys())
            print(f"Table {i + 1}: {len(rows)} rows | Columns: {cols}")
            all_records.extend(rows)
        else:
            print(f"Table {i + 1}: empty or no parseable rows, skipped.")

    return all_records

def save_csv(records, path=OUTPUT_FILE):
    if not records:
        print("Nothing to save.")
        return
    keys = list(records[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)
    print(f"\nSaved {len(records)} records to {path}")


def preview(records, n=15):
    if not records:
        print("No records to display.")
        return

    cols = list(records[0].keys())
    col_w = 20
    separator = "-" * (col_w * len(cols) + 2 * len(cols))

    print(f"\n{'='*70}")
    print(f"  IPL TATA 2022 AUCTION - {len(records)} records scraped")
    print(f"{'='*70}")
    print("  ".join(str(c)[:col_w].ljust(col_w) for c in cols))
    print(separator)

    for rec in records[:n]:
        print("  ".join(str(rec.get(c, ""))[:col_w].ljust(col_w) for c in cols))

    if len(records) > n:
        print(f"\n  ... and {len(records) - n} more rows. See {OUTPUT_FILE}")
    print(f"{'='*70}\n")

def main():
    print("IPL Tata 2022 Auction Scraper\n")
    html = fetch_page(URL)
    records = scrape_all_tables(html)
    preview(records)
    save_csv(records)
if __name__ == "__main__":
    main()