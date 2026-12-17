# Recap: Reading Data from CSV, the Web, and SQLite

This recap has three beginner programs:

1. **CSV** — read `books.csv`
2. **Web** — download a word list with `requests`
3. **SQLite** — read rows from the `books` table in `library.db`

Most of each program is already written. Fill in the `TODO` parts.

### Test data

There is one CSV file: `books.csv` — 18 books:


```csv
id,title,author,category,price,stock
1,Python Crash Course,Eric Matthes,Python,34.90,8
2,Fluent Python,Luciano Ramalho,Python,54.50,4
3,Automate the Boring Stuff with Python,Al Sweigart,Python,29.95,12
4,Effective Python,Brett Slatkin,Python,42.00,3
5,Think Python,Allen B. Downey,Python,27.30,9
6,Learning Web Design,Jennifer Robbins,Web,39.90,5
7,Eloquent JavaScript,Marijn Haverbeke,Web,31.45,7
8,CSS: The Definitive Guide,Eric A. Meyer,Web,46.20,2
9,Web Security Basics,Sarah Clarke,Web,36.00,0
10,Python for Data Analysis,Wes McKinney,Data,49.99,6
11,Storytelling with Data,Cole Nussbaumer Knaflic,Data,33.50,4
12,Data Science from Scratch,Joel Grus,Data,41.25,3
13,The Elements of Statistical Learning,Trevor Hastie,Data,68.00,2
14,Grokking Algorithms,Aditya Bhargava,Algorithms,35.80,7
15,Introduction to Algorithms,Thomas H. Cormen,Algorithms,89.00,2
16,The Algorithm Design Manual,Steven S. Skiena,Algorithms,64.30,1
17,Clean Code,Robert C. Martin,Software,38.90,5
18,The Pragmatic Programmer,Andrew Hunt,Software,43.20,4
```


### SQLite setup

Before the SQLite task, run the separate setup script:

```python
import sqlite3

DB_PATH = "library.db"

BOOKS = [
    (1, "Python Crash Course", "Eric Matthes", "Python", 34.90, 8),
    (2, "Fluent Python", "Luciano Ramalho", "Python", 54.50, 4),
    (3, "Automate the Boring Stuff with Python", "Al Sweigart", "Python", 29.95, 12),
    (4, "Effective Python", "Brett Slatkin", "Python", 42.00, 3),
    (5, "Think Python", "Allen B. Downey", "Python", 27.30, 9),
    (6, "Learning Web Design", "Jennifer Robbins", "Web", 39.90, 5),
    (7, "Eloquent JavaScript", "Marijn Haverbeke", "Web", 31.45, 7),
    (8, "CSS: The Definitive Guide", "Eric A. Meyer", "Web", 46.20, 2),
    (9, "Web Security Basics", "Sarah Clarke", "Web", 36.00, 0),
    (10, "Python for Data Analysis", "Wes McKinney", "Data", 49.99, 6),
    (11, "Storytelling with Data", "Cole Nussbaumer Knaflic", "Data", 33.50, 4),
    (12, "Data Science from Scratch", "Joel Grus", "Data", 41.25, 3),
    (13, "The Elements of Statistical Learning", "Trevor Hastie", "Data", 68.00, 2),
    (14, "Grokking Algorithms", "Aditya Bhargava", "Algorithms", 35.80, 7),
    (15, "Introduction to Algorithms", "Thomas H. Cormen", "Algorithms", 89.00, 2),
    (16, "The Algorithm Design Manual", "Steven S. Skiena", "Algorithms", 64.30, 1),
    (17, "Clean Code", "Robert C. Martin", "Software", 38.90, 5),
    (18, "The Pragmatic Programmer", "Andrew Hunt", "Software", 43.20, 4),
]

conn = sqlite3.connect(DB_PATH)

conn.execute("DROP TABLE IF EXISTS books")
conn.execute("""
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
)
""")

for book in BOOKS:
    conn.execute(
        """INSERT INTO books (id, title, author, category, price, stock)
           VALUES (?, ?, ?, ?, ?, ?)""",
        book,
    )

conn.commit()
conn.close()

print(f"Created {DB_PATH} with {len(BOOKS)} books")
```


```bash
python create_library_db.py
```

## 1. CSV file

The program reads `books.csv`, converts `price` and `stock` to numbers, 
and prints a few simple reports.


```python
import csv

CSV_PATH = "books.csv"

with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    books = list(...)

print("Number of books:", len(books))

# Values from CSV are strings: convert numbers once.
for book in books:
    book["price"] = float(book["price"])
    book["stock"] = int(book["stock"])

# Example: all Python books
python_books = [book for book in books if ...]
print("\nPython books:", len(python_books))
for book in python_books:
    print(f"  {book['title']} - EUR {book['price']:.2f}")

# TODO 1: books that cost less than 35 EUR (finish the condition)
cheap_books = [book for book in books if ...]
print("\nBooks under EUR 35:", len(cheap_books))
for book in cheap_books:
    print(f"  {book['title']} - EUR {book['price']:.2f}")

# TODO 2: books that are out of stock (finish the condition)
out_of_stock = [book for book in books if ...]
print("\nOut of stock:", len(out_of_stock))
for book in out_of_stock:
    print(" ", book["title"])

# Example: total number of copies in stock
total_copies = sum(... for book in books)
print("\nTotal copies in stock:", total_copies)

prices = [book["price"] for book in books]

# TODO 3: cheapest and most expensive price (use min / max)
cheapest = ...
most_expensive = ...
print(f"\nCheapest price: {cheapest:.2f}")
print(f"Most expensive price: {most_expensive:.2f}")

# TODO 4: average price
average_price = ...
print(f"Average price: {average_price:.2f}")

# Example: the book with the lowest price
lowest_book = min(books, key=...)
print(f"\nLowest-priced book: {lowest_book['title']} ({lowest_book['price']:.2f})")
```


## 2. Web: Unix words

This program downloads a plain-text file with one word per line (about 236,000 words) and answers simple questions about it.

- `response.text` is the file as one big string; `splitlines()` turns it into a list of words.
- `max(all_words, key=len)` finds the longest word; `min(all_words, key=len)` finds the shortest one.
- `sorted(long_words, key=str.lower)` sorts words alphabetically and ignores upper/lower case.

```python
import requests

URL = "https://raw.githubusercontent.com/janbodnar/Python-Skolenie/refs/heads/master/data/unix-words.txt"

response = requests.get(URL, timeout=10)
response.raise_for_status()  # stop on HTTP errors such as 404 or 500

content = response.text
all_words = content.splitlines()

print("Total words:", len(all_words))

words_q = [word for word in all_words if word.startswith(("q", "Q"))]
# TODO 1: words that start with x or X (finish the condition)
words_x = [word for word in all_words if ...]
print("q words", len(words_q), words_q[50:80])
print("x words", len(words_x), words_x[20:50])

# TODO 2: words with at least 15 letters (finish the condition)
long_words = [word for word in all_words if ...]
print("\nWords with 15+ letters:", len(long_words))

# Example: the longest word
longest_word = max(all_words, key=len)
# TODO 3: the shortest word (use min)
shortest_word = ...
print("Longest word:", longest_word, len(longest_word))
print("Shortest word:", shortest_word, len(shortest_word))

# TODO 4: sort the 15+ letter words alphabetically, ignoring case
long_words_sorted = sorted(long_words, key=...)
print("\nFirst 10 long words (A-Z):", long_words_sorted[:10])

# Example: words ending in "ing"
ing_words = [word for word in all_words if word.lower().endswith("ing")]
print("\nWords ending in -ing:", len(ing_words))

# TODO 5: sort the -ing words by length, shortest first
shortest_ing = sorted(ing_words, key=...)
print("Shortest -ing words:", shortest_ing[:5])
```

## 3. SQLite

First run the setup script (see [SQLite setup](#sqlite-setup)):

```bash
python create_library_db.py
```

This creates `library.db` with one table, `books`:

```text
id, title, author, category, price, stock
```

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
python_books = [row for row in rows if ...]
print("\nPython books:", len(python_books))
for row in python_books:
    print(f"  {row['title']} - EUR {row['price']:.2f}")

# TODO 1: keep only rows with price < 35 (finish the condition)
cheap_books = [row for row in rows if ...]
print("\nBooks under EUR 35:", len(cheap_books))
for row in cheap_books:
    print(f"  {row['title']} - EUR {row['price']:.2f}")

# TODO 2: keep only rows with stock == 0 (finish the condition)
out_of_stock = [row for row in rows if ...]
print("\nOut of stock:", len(out_of_stock))
for row in out_of_stock:
    print(" ", row["title"])

# Example: all prices in a list
prices = [row["price"] for row in rows]

# TODO 3: cheapest and most expensive price (use min / max)
cheapest = ...
most_expensive = ...
print(f"\nCheapest price: {cheapest:.2f}")
print(f"Most expensive price: {most_expensive:.2f}")
```



## Riesenia

### CSV

```python
import csv

CSV_PATH = "books.csv"

with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    books = list(reader)

    print(books)

print("Number of books:", len(books))

# Values from CSV are strings: convert numbers once.
for book in books:
    book["price"] = float(book["price"])
    book["stock"] = int(book["stock"])

# Example: all Python books
python_books = [book for book in books if book['category'] == "Python"]
print("\nPython books:", len(python_books))
for book in python_books:
    print(f"  {book['title']} - EUR {book['price']:.2f}")

# TODO 1: books that cost less than 35 EUR (finish the condition)
cheap_books = [book for book in books if book["price"] < 35]
print("\nBooks under EUR 35:", len(cheap_books))
for book in cheap_books:
    print(f"  {book['title']} - EUR {book['price']:.2f}")

# TODO 2: books that are out of stock (finish the condition)
out_of_stock = [book for book in books if book['stock'] == 0]
print("\nOut of stock:", len(out_of_stock))
for book in out_of_stock:
    print(" ", book["title"])

# Example: total number of copies in stock
total_copies = sum(book['stock'] for book in books)
print("\nTotal copies in stock:", total_copies)

prices = [book["price"] for book in books]

# TODO 3: cheapest and most expensive price (use min / max)
cheapest = min(prices)
most_expensive = max(prices)
print(f"\nCheapest price: {cheapest:.2f}")
print(f"Most expensive price: {most_expensive:.2f}")

# TODO 4: average price
average_price = sum(prices) / len(prices)
print(f"Average price: {average_price:.2f}")

# Example: the book with the lowest price
lowest_book = min(books, key=lambda book: book['price'])
print(f"\nLowest-priced book: {lowest_book['title']} ({lowest_book['price']:.2f})")
```


## Words, dictionary

```python
import requests

URL = "https://raw.githubusercontent.com/janbodnar/Python-Skolenie/refs/heads/master/data/unix-words.txt"

response = requests.get(URL, timeout=10)
response.raise_for_status()  # stop on HTTP errors such as 404 or 500

content = response.text
all_words = content.splitlines()

print("Total words:", len(all_words))

words_q = [word for word in all_words if word.startswith(("q", "Q"))]
# TODO 1: words that start with x or X (finish the condition)
words_x = [word for word in all_words if word.startswith('x') or word.startswith('X')]
print("q words", len(words_q), words_q[50:80])
print("x words", len(words_x), words_x[20:50])

# TODO 2: words with at least 15 letters (finish the condition)
long_words = [word for word in all_words if len(word) >= 15]
print("\nWords with 15+ letters:", len(long_words))

# Example: the longest word
longest_word = max(all_words, key=len)
# TODO 3: the shortest word (use min)
shortest_word = min(all_words, key=len)
print("Longest word:", longest_word, len(longest_word))
print("Shortest word:", shortest_word, len(shortest_word))

# TODO 4: sort the 15+ letter words alphabetically, ignoring case
long_words_sorted = sorted(long_words, key=str.lower)
print("\nFirst 10 long words (A-Z):", long_words_sorted[:10])

# Example: words ending in "ing"
ing_words = [word for word in all_words if word.lower().endswith("ing")]
print("\nWords ending in -ing:", len(ing_words))

# TODO 5: sort the -ing words by length, shortest first
shortest_ing = sorted(ing_words, key=len)
print("Shortest -ing words:", shortest_ing[:5])
```


## SQLite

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
python_books = [row for row in rows if row['category'] == "Python"]
print("\nPython books:", len(python_books))
for row in python_books:
    print(f"  {row['title']} - EUR {row['price']:.2f}")

# TODO 1: keep only rows with price < 35 (finish the condition)
cheap_books = [row for row in rows if row['price'] < 35]
print("\nBooks under EUR 35:", len(cheap_books))
for row in cheap_books:
    print(f"  {row['title']} - EUR {row['price']:.2f}")

# TODO 2: keep only rows with stock == 0 (finish the condition)
out_of_stock = [row for row in rows if row['stock'] == 0]
print("\nOut of stock:", len(out_of_stock))
for row in out_of_stock:
    print(" ", row["title"])

# Example: all prices in a list
prices = [row["price"] for row in rows]

# TODO 3: cheapest and most expensive price (use min / max)
cheapest = min(prices)
most_expensive = max(prices)
print(f"\nCheapest price: {cheapest:.2f}")
print(f"Most expensive price: {most_expensive:.2f}")
```














