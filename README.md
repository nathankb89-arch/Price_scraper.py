# Price Scraper + Currency Converter

A beginner Python project that scrapes book prices from **Books to Scrape**, converts them from **GBP (£)** to **KES**, displays the results in a table, and saves them into a CSV file.

## Features

* Scrape book titles and prices
* Convert GBP → KES using an exchange rate API
* Display results using pandas
* Save output to CSV
* Basic error handling

## Technologies

* Python
* Requests
* BeautifulSoup
* Pandas

## Installation

```bash
pip install requests beautifulsoup4 pandas
```

## Run

```bash
python price_scraper.py
```

## Output

Example:

```text
Title                     Price_GBP   Price_KES
A Light in the Attic      51.77       8981.76
```

Output is saved as:

```text
book_prices_kes.csv
```

## Author

Nathan Kiprono
