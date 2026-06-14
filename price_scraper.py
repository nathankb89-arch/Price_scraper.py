import requests
from bs4 import BeautifulSoup
import pandas as pd


# -------------------------
# FUNCTION 1: SCRAPE BOOKS
# -------------------------
def scrape_books():

    url = "https://books.toscrape.com/"

    try:
        response = requests.get(url)

        # Raise error if website fails
        response.raise_for_status()

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    # Select first 10 books
    products = soup.find_all("article", class_="product_pod")[:10]

    for product in products:

        title = product.h3.a["title"]

        price_text = product.find(
            "p",
            class_="price_color"
        ).text

        # Keep only digits and decimal point
        clean_price = ""

        for character in price_text:
            if character.isdigit() or character == ".":
                clean_price += character

        price = float(clean_price)
        books.append({
            "Title": title,
            "Price_GBP": price
        })

    return books


# -------------------------
# FUNCTION 2: GET RATE
# -------------------------
def get_exchange_rate():

    api_url = (
        "https://open.er-api.com/v6/latest/GBP"
    )

    try:

        response = requests.get(api_url)

        response.raise_for_status()

        data = response.json()

        return data["rates"]["KES"]

    except requests.exceptions.RequestException as error:

        print("API Error:", error)

        return None


# -------------------------
# FUNCTION 3: CONVERT
# -------------------------
def convert_prices(products, rate):

    for item in products:

        converted = item["Price_GBP"] * rate

        item["Price_KES"] = round(
            converted,
            2
        )

    return products


# -------------------------
# MAIN PROGRAM
# -------------------------

books = scrape_books()

if books:

    exchange_rate = get_exchange_rate()

    if exchange_rate:

        books = convert_prices(
            books,
            exchange_rate
        )

        # Convert into table
        df = pd.DataFrame(books)

        print("\nBOOK PRICES\n")

        print(df)

        # Save CSV
        df.to_csv(
            "book_prices_kes.csv",
            index=False
        )

        print(
            "\nSaved as book_prices_kes.csv"
        )