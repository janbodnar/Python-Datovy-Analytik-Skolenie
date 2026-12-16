# HTML data scraping with selectolax

The `selectolax` is a fast HTML5 parser with CSS selector syntax. It is an  
alternative to BeautifulSoup.  

https://selectolax.readthedocs.io/en/latest/lexbor.html  

## Installation

```bash
pip install selectolax
```

## The parser class

Current versions of selectolax (1.0+) use the Lexbor backend:  

```python
from selectolax.lexbor import LexborHTMLParser
```

Older tutorials and examples use the Modest backend, which is deprecated:  

```python
from selectolax.parser import HTMLParser
```

In selectolax 1.0 the old import raises an error. If you copy an older  
example, replace `from selectolax.parser import HTMLParser` with `from  
selectolax.lexbor import LexborHTMLParser` and use `LexborHTMLParser(...)`  
instead of `HTMLParser(...)`. The API is nearly identical.  

## Test file

Save the following HTML as `index.html` (it is also included in this folder).  
Run the examples from the `web-scrape` directory.  

```html
<!DOCTYPE html>
<html>
    <head>
        <title>Header</title>
        <meta charset="utf-8">
    </head>

    <body>
        <h2>Operating systems</h2>

        <ul id="mylist" style="width:150px">
            <li>Solaris</li>
            <li>FreeBSD</li>
            <li>Debian</li>
            <li>NetBSD</li>
            <li>Windows</li>
        </ul>

        <p>
          FreeBSD is an advanced computer operating system used to
          power modern servers, desktops, and embedded platforms.
        </p>

        <p>
          Debian is a Unix-like computer operating system that is
          composed entirely of free software.
        </p>

    </body>
</html>
```

## Load from HTML text

Get the first match with `css_first`.  

```python
from selectolax.lexbor import LexborHTMLParser

html = '''
<html>
<body>
<p>an old falcon</p>
</body>
</html>
'''

tree = LexborHTMLParser(html)
p = tree.css_first('p')
print(p.text())

body = tree.css_first('body')
print(repr(body.html))
```

## Fetch title from webpage

Create an HTTP GET request with the `httpx` module and fetch the `title` tag.  

```python
from selectolax.lexbor import LexborHTMLParser

import httpx

r = httpx.get('https://quotes.toscrape.com/', timeout=10.0)
r.raise_for_status()

tree = LexborHTMLParser(r.text)
title = tree.css_first('title')
print(title.text(strip=True))
```

## Always specify encoding when reading local files

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

tree = LexborHTMLParser(html)
print(tree.css_first('title').text())
```

If the encoding is not UTF-8, pass it to `open()`. When parsing bytes  
directly, you can use `LexborHTMLParser(data, encoding=True)` to make  
selectolax detect the encoding from the HTML.  

## Basics

The `html` attribute returns HTML code. The `tag` attribute returns tag name.  
The `text` method returns the containing text.  

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    node = tree.css_first('ul')
    print(node.html)

    print('---------------------')

    for e in node.iter():
        print(f'tag: {e.tag}, text: {e.text()}')
```

---

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    ul_tag = tree.css_first('ul')

    print(ul_tag.html)
    print(ul_tag.tag)
    print(ul_tag.parent.tag)
    print(ul_tag.child.text())
    print(ul_tag.last_child.text())
    print(ul_tag.attributes)
```

## Attributes and links

Tag attributes are available in the `attributes` dictionary. Use `.get()` so  
missing attributes return `None` instead of raising an error.  

```python
from urllib.parse import urljoin

import httpx
from selectolax.lexbor import LexborHTMLParser

url = 'https://books.toscrape.com/'
r = httpx.get(url, timeout=10.0, follow_redirects=True)
r.raise_for_status()

tree = LexborHTMLParser(r.text)
for card in tree.css('article.product_pod')[:3]:
    link = card.css_first('h3 a')
    title = link.attributes.get('title')
    href = link.attributes.get('href')
    price = card.css_first('p.price_color').text(strip=True)
    print(title, '|', price, '|', urljoin(url, href))
```

```text
A Light in the Attic | £51.77 | https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html
Tipping the Velvet | £53.74 | https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html
Soumission | £50.10 | https://books.toscrape.com/catalogue/soumission_998/index.html
```

## Handling missing elements

`css()` always returns a list (possibly empty). `css_first()` returns `None`  
when nothing matches, so check the result before calling `.text()`.  

```python
from selectolax.lexbor import LexborHTMLParser

tree = LexborHTMLParser('<html><body><p>hello</p></body></html>')

missing = tree.css_first('div.price')
if missing is None:
    print('price not found')
```

Real pages often have optional fields (price, phone, location). Missing data  
is normal, so write your parser so that one missing field does not crash the  
whole scrape.  

## Traversing nodes

Traversing all nodes with `traverse`.  

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    root = tree.root

    for e in root.traverse():
        print(e.tag)
```

## Child iteration

Iterating children with `iter`.  

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    node = tree.css_first('ul')
    print(node.html)

    print('---------------------')

    for e in node.iter():
        print(f'tag: {e.tag}, text: {e.text()}')
```

## Extract text data

We get tag text with the `text` method. To strip excessive white space, we can  
use the `strip` parameter or regular expressions. The `strip` parameter is not  
very flexible. `text(separator=' ')` also lets you join text split by inner  
tags such as `<br>`.  

```python
from selectolax.lexbor import LexborHTMLParser

import re

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    ps = tree.css('p')

    for tag in ps:
        # print(tag.text(strip=True))
        # print(tag.text(strip=True).strip())
        pattern = re.compile(r' {2,}')
        line = tag.text()
        print(re.sub(pattern, ' ', line))
```

## Unwrapping tags

We can remove/unwrap tags with `unwrap` or `unwrap_tags`.  

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    tree.unwrap_tags(['ul', 'h2', 'p'])

    # tags = tree.tags('p')
    # for e in tags:
    #     e.unwrap()

    print(tree.root.html)

    print('---------------------')
```

## The text_contains method

We can select specific text with `text_contains`. `select()` returns a  
chainable selector object; the matching nodes are in `.matches`.  

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    matches = [node.text().strip() for node in tree.select('p').text_contains("FreeBSD").matches]

    print(matches)
```

## `css` and `select`

- `tree.css('p')` returns a Python `list` of matching nodes.  
- `tree.select('p')` returns a selector object that can be chained with  
  filters such as `.text_contains(...)` or `.matches`.  

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)

    # list of nodes
    odd_items = tree.css('body li:nth-child(odd)')
    print([e.text(strip=True) for e in odd_items])

    # chainable selector
    only_freebsd = tree.select('p').text_contains('FreeBSD').matches
    print([e.text(strip=True) for e in only_freebsd])
```

Note: with the Lexbor backend you cannot call `.css()` on the result of  
`tree.select(...)` (it raises `NotImplementedError`). Use a combined CSS  
selector such as `tree.css('body li:nth-child(odd)')`, or call `.css()` on a  
single node returned by `css_first()`.  

## Removing tags

Removing tags with `strip_tags`.  

```python
from selectolax.lexbor import LexborHTMLParser

with open('index.html', encoding='utf-8') as f:
    html = f.read()

    tree = LexborHTMLParser(html)
    root = tree.root
    root.strip_tags(['head', 'h2'])

    print(root.html)
```

## Real example: Books to Scrape

Books to Scrape is a public sandbox made for learning scraping. It has the  
same list -> detail structure as a real listing site.  

```python
from urllib.parse import urljoin

import httpx
from selectolax.lexbor import LexborHTMLParser

url = 'https://books.toscrape.com/'
r = httpx.get(url, timeout=10.0, follow_redirects=True)
r.raise_for_status()

tree = LexborHTMLParser(r.text)
books = []

for card in tree.css('article.product_pod'):
    link = card.css_first('h3 a')
    price = card.css_first('p.price_color')
    rating = card.css_first('p.star-rating')

    if link is None or price is None:
        continue

    books.append({
        'title': link.attributes.get('title'),
        'price': price.text(strip=True),
        'rating': rating.attributes.get('class', '').replace('star-rating', '').strip() if rating else '',
        'url': urljoin(url, link.attributes.get('href', '')),
    })

print(len(books))
for book in books[:3]:
    print(book)
```

The rating is stored as a CSS class, for example `<p class="star-rating  
Three">`, so it is extracted from `attributes['class']`.  

## selectolax vs BeautifulSoup

Both libraries parse HTML and support CSS selectors. BeautifulSoup is more  
tolerant of broken HTML and has a larger ecosystem; selectolax is much faster  
and has a smaller memory footprint because parsing runs in C.  

Quick benchmark on the Books to Scrape home page (install BeautifulSoup with  
`pip install beautifulsoup4 lxml` for the comparison):  

```python
import time

import httpx
from bs4 import BeautifulSoup
from selectolax.lexbor import LexborHTMLParser

html = httpx.get('https://books.toscrape.com/', timeout=10.0).text
N = 20

start = time.perf_counter()
for _ in range(N):
    LexborHTMLParser(html).css('article.product_pod')
selectolax_time = time.perf_counter() - start

start = time.perf_counter()
for _ in range(N):
    BeautifulSoup(html, 'lxml').select('article.product_pod')
bs4_time = time.perf_counter() - start

print(f'selectolax: {selectolax_time / N * 1000:.2f} ms')
print(f'BeautifulSoup + lxml: {bs4_time / N * 1000:.2f} ms')
```

Typical result: selectolax is roughly 20-30x faster. For a few pages it does  
not matter; for thousands of pages the difference is noticeable.  

If you want to learn BeautifulSoup too, see  
https://zetcode.com/python/beautifulsoup/.  
