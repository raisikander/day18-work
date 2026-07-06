import requests
from bs4 import BeautifulSoup
import json
import csv
import time

# Base URL
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

# Browser Header
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Empty list
books = []

# 3 pages scrape karenge
for page in range(1, 4):

    print(f"Scraping Page {page}")

    url = base_url.format(page)

    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, "html.parser")

        # CSS Selector
        all_books = soup.select("article.product_pod")

        for book in all_books:

            title = book.select_one("h3 a")["title"]

            price = book.select_one("p.price_color").text

            availability = book.select_one("p.instock.availability").text.strip()

            data = {
                "Title": title,
                "Price": price,
                "Availability": availability
            }

            books.append(data)

    else:

        print("Page Not Found")

    # Rate Limiting
    time.sleep(2)

# ---------------- CSV ----------------

with open("books.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["Title", "Price", "Availability"])

    for book in books:

        writer.writerow([
            book["Title"],
            book["Price"],
            book["Availability"]
        ])

# ---------------- JSON ----------------

with open("books.json", "w", encoding="utf-8") as file:

    json.dump(books, file, indent=4)

print("Done! CSV and JSON files created.")