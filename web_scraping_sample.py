import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com/"

# Send GET request
response = requests.get(url)

print("Status Code:", response.status_code)

# Convert HTML into BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all("article", class_="product_pod")

print("\nBooks found:\n")

# Extract book name and price
for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text

    print("Book:", title)
    print("Price:", price)
    print("-" * 40)
