# Recap: CSV, Web, and SQLite — Solutions

Complete solutions for the `TODO` gaps in [`recap_csv_web_sqlite.md`](recap_csv_web_sqlite.md). Run from the project root. For the SQLite program, run the setup script from the handout (`python create_library_db.py`) first.

## 1. CSV file

```python
import csv

CSV_PATH = "books.csv"

with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    books = list(reader)

print("Number of books:", len(books))

# Values from CSV are strings: convert numbers once.
for book in books:
    book["price"] = float(book["price"])
    book["stock"] = int(book["stock"])

# Example: all Python books
python_books = [book for book in books if book["category"] == "Python"]
print("\nPython books:", len(python_books))
for book in python_books:
    print(f"  {book['title']} - EUR {book['price']:.2f}")

# Books that cost less than 35 EUR
cheap_books = [book for book in books if book["price"] < 35]
print("\nBooks under EUR 35:", len(cheap_books))
for book in cheap_books:
    print(f"  {book['title']} - EUR {book['price']:.2f}")

# Books that are out of stock
out_of_stock = [book for book in books if book["stock"] == 0]
print("\nOut of stock:", len(out_of_stock))
for book in out_of_stock:
    print(" ", book["title"])

# Total number of copies in stock
total_copies = sum(book["stock"] for book in books)
print("\nTotal copies in stock:", total_copies)

prices = [book["price"] for book in books]

# Cheapest and most expensive price
cheapest = min(prices)
most_expensive = max(prices)
print(f"\nCheapest price: {cheapest:.2f}")
print(f"Most expensive price: {most_expensive:.2f}")

# Average price
average_price = sum(prices) / len(prices)
print(f"Average price: {average_price:.2f}")

# The book with the lowest price
lowest_book = min(books, key=lambda book: book["price"])
print(f"\nLowest-priced book: {lowest_book['title']} ({lowest_book['price']:.2f})")
```

## 2. Web: Unix words

```python
import requests

URL = "https://raw.githubusercontent.com/janbodnar/Python-Skolenie/refs/heads/master/data/unix-words.txt"

response = requests.get(URL, timeout=10)
response.raise_for_status()  # stop on HTTP errors such as 404 or 500

content = response.text
all_words = content.splitlines()

print("Total words:", len(all_words))

words_q = [word for word in all_words if word.startswith(("q", "Q"))]
# Words that start with x or X
words_x = [word for word in all_words if word.startswith(("x", "X"))]
print("q words", len(words_q), words_q[50:80])
print("x words", len(words_x), words_x[20:50])

# Words with at least 15 letters
long_words = [word for word in all_words if len(word) >= 15]
print("\nWords with 15+ letters:", len(long_words))

# The longest word and the shortest word
longest_word = max(all_words, key=len)
shortest_word = min(all_words, key=len)
print("Longest word:", longest_word, len(longest_word))
print("Shortest word:", shortest_word, len(shortest_word))

# Sort the 15+ letter words alphabetically, ignoring case
long_words_sorted = sorted(long_words, key=str.lower)
print("\nFirst 10 long words (A-Z):", long_words_sorted[:10])

# Words ending in "ing"
ing_words = [word for word in all_words if word.lower().endswith("ing")]
print("\nWords ending in -ing:", len(ing_words))

# Sort the -ing words by length, shortest first
shortest_ing = sorted(ing_words, key=len)
print("Shortest -ing words:", shortest_ing[:5])
```

## 3. SQLite

```python
import sqlite3

DB_PATH = "library.db"

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row  # rows can now be read by column name

# Read all rows, step by step
cursor = conn.execute("SELECT title, author, category, price, stock FROM books")
rows = cursor.fetchall()
conn.close()

print("Number of rows:", len(rows))
print("First row title:", rows[0]["title"])

# Example: all Python books
python_books = [row for row in rows if row["category"] == "Python"]
print("\nPython books:", len(python_books))
for row in python_books:
    print(f"  {row['title']} - EUR {row['price']:.2f}")

# Keep only rows with price < 35
cheap_books = [row for row in rows if row["price"] < 35]
print("\nBooks under EUR 35:", len(cheap_books))
for row in cheap_books:
    print(f"  {row['title']} - EUR {row['price']:.2f}")

# Keep only rows with stock == 0
out_of_stock = [row for row in rows if row["stock"] == 0]
print("\nOut of stock:", len(out_of_stock))
for row in out_of_stock:
    print(" ", row["title"])

# All prices in a list
prices = [row["price"] for row in rows]

# Cheapest and most expensive price
cheapest = min(prices)
most_expensive = max(prices)
print(f"\nCheapest price: {cheapest:.2f}")
print(f"Most expensive price: {most_expensive:.2f}")
```
