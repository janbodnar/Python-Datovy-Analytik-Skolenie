# Web scraping

Web scraping means downloading web pages and extracting data from their HTML.  
It is useful when a site has no API, or when its API does not provide the data  
you need.  

This chapter is a short course in four parts:  

1. [httpx.md](httpx.md) - making HTTP requests (sync and async)  
2. [selectolax.md](selectolax.md) - parsing HTML with CSS selectors  
3. [playwright.md](playwright.md) - scraping JavaScript-rendered pages  
4. This page - a complete example: scraping flat listings from Bazos into CSV  

## Installation

```bash
pip install httpx selectolax
```

Playwright is optional and installed separately - see  
[playwright.md](playwright.md).  

## Rules before you scrape

- Check `robots.txt` of the site. It tells crawlers which paths are allowed:  

```python
from urllib.robotparser import RobotFileParser

rp = RobotFileParser()
rp.set_url('https://www.bazos.sk/robots.txt')
rp.read()
print(rp.can_fetch('*', 'https://reality.bazos.sk/predam/byt/'))
```

- Read the terms of service and do not collect personal data without a legal  
  reason (GDPR applies in Slovakia/EU).  
- Be polite: identify your script with a User-Agent, keep concurrency low, and  
  sleep between batches. A scraper sending hundreds of requests per second is  
  effectively a small denial-of-service attack.  
- Prefer an official API if the site offers one.  
- When learning, use public sandboxes: `https://books.toscrape.com`,  
  `https://quotes.toscrape.com`, `https://www.scrapethissite.com/pages/`.  

## Complete example: Bazos flats

The script below downloads the first pages of flat listings from  
`https://reality.bazos.sk/predam/byt/`, parses the listing cards with  
`selectolax`, and saves structured records to a CSV file (UTF-8 with BOM, so  
Slovak characters open correctly in Excel).  

Bazos currently shows 40 listings per page. Each page has an offset in the URL  
(`/predam/byt/40/`, `/predam/byt/80/`, ...). There are over 300 pages of  
flats, so the script limits itself to 2 pages by default (`--pages`). Do not  
scrape the whole site without a good reason.  

### How it works

1. Fetch the first listing page and read the total number of ads.  
2. Build URLs for the remaining pages from the offset (`40`, `80`, ...).  
3. Download pages in small batches (3 at a time) with a 1 second pause between  
   batches, using one shared `httpx.AsyncClient`.  
4. Parse each listing card: id, title, price, price in EUR as a number,  
   location, and URL.  
5. Deduplicate by ad id (listings shift between pages while scraping) and  
   write the result to CSV.  

```python
import argparse
import asyncio
import csv
import math
import re
from pathlib import Path

import httpx
from selectolax.lexbor import LexborHTMLParser

BASE_URL = 'https://reality.bazos.sk'
LIST_URL = f'{BASE_URL}/predam/byt/'
PER_PAGE = 40

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) Python-Data-Analyst-Course/1.0'
}

TOTAL_ADS_RE = re.compile(r'inzerátov z\s+([\d\s\u00a0]+)')
PRICE_RE = re.compile(r'([\d\s\u00a0]+)\s*€')
AD_ID_RE = re.compile(r'/inzerat/(\d+)/')


def parse_total_ads(html: str) -> int:
    tree = LexborHTMLParser(html)
    main = tree.css_first('div.maincontent')
    if main is None:
        raise ValueError('Main content not found')

    match = TOTAL_ADS_RE.search(main.text())
    if match is None:
        raise ValueError('Could not find the number of ads')
    return int(re.sub(r'\D', '', match.group(1)))


def parse_price_eur(price_text: str) -> int | None:
    match = PRICE_RE.search(price_text)
    if match is None:
        return None
    return int(re.sub(r'\D', '', match.group(1)))


def parse_listing(node) -> dict | None:
    link = node.css_first('h2.nadpis a')
    if link is None:
        return None

    href = link.attributes.get('href', '')
    id_match = AD_ID_RE.search(href)
    if id_match is None:
        return None

    price_node = node.css_first('div.inzeratycena')
    location_node = node.css_first('div.inzeratylok')
    price = price_node.text(strip=True) if price_node else ''

    return {
        'id': id_match.group(1),
        'title': link.text(strip=True),
        'price': price,
        'price_eur': parse_price_eur(price),
        'location': location_node.text(strip=True, separator=', ') if location_node else '',
        'url': f'{BASE_URL}{href}',
    }


def parse_listings(html: str) -> list[dict]:
    tree = LexborHTMLParser(html)
    listings = []
    for node in tree.css('div.inzeraty.inzeratyflex'):
        listing = parse_listing(node)
        if listing is not None:
            listings.append(listing)
    return listings


async def fetch_pages(client: httpx.AsyncClient, urls: list[str],
                      batch_size: int = 3, delay: float = 1.0) -> list[str | None]:
    pages: list[str | None] = []
    for start in range(0, len(urls), batch_size):
        batch = urls[start:start + batch_size]
        responses = await asyncio.gather(
            *(client.get(page_url) for page_url in batch),
            return_exceptions=True,
        )
        for page_url, response in zip(batch, responses):
            if isinstance(response, Exception):
                print(f'Failed {page_url}: {response}')
                pages.append(None)
                continue
            try:
                response.raise_for_status()
            except httpx.HTTPStatusError as exc:
                print(f'Failed {page_url}: {exc}')
                pages.append(None)
                continue
            pages.append(response.text)

        if start + batch_size < len(urls):
            await asyncio.sleep(delay)
    return pages


def write_csv(records: list[dict], output: Path) -> None:
    fieldnames = ['id', 'title', 'price', 'price_eur', 'location', 'url']
    with output.open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


async def launch(max_pages: int, output: Path) -> None:
    async with httpx.AsyncClient(
        headers=HEADERS,
        timeout=15.0,
        follow_redirects=True,
        transport=httpx.AsyncHTTPTransport(retries=2),
    ) as client:
        first_pages = await fetch_pages(client, [LIST_URL])
        if not first_pages[0]:
            print('Could not download the first page')
            return

        total_ads = parse_total_ads(first_pages[0])
        total_pages = math.ceil(total_ads / PER_PAGE)
        pages_to_fetch = min(max_pages, total_pages)
        print(f'Found {total_ads} ads ({total_pages} pages), '
              f'scraping {pages_to_fetch} page(s)')

        offsets = [i * PER_PAGE for i in range(1, pages_to_fetch)]
        page_urls = [f'{LIST_URL}{offset}/' for offset in offsets]
        if page_urls:
            await asyncio.sleep(1.0)
        other_pages = await fetch_pages(client, page_urls)
        all_pages = first_pages + other_pages

    records: list[dict] = []
    seen_ids: set[str] = set()
    for html in all_pages:
        if html is None:
            continue
        for listing in parse_listings(html):
            if listing['id'] not in seen_ids:
                seen_ids.add(listing['id'])
                records.append(listing)

    write_csv(records, output)
    print(f'Saved {len(records)} listings to {output}')


def main() -> None:
    parser = argparse.ArgumentParser(description='Scrape flat listings from Bazos')
    parser.add_argument('--pages', type=int, default=2,
                        help='maximum number of listing pages (40 ads per page)')
    parser.add_argument('--output', type=Path, default=Path('byty.csv'),
                        help='output CSV file')
    args = parser.parse_args()
    asyncio.run(launch(args.pages, args.output))


if __name__ == '__main__':
    main()
```

Run it with:  

```bash
python scrape_bazos.py --pages 2 --output byty.csv
```

Example output:  

```text
Found 13002 ads (326 pages), scraping 2 page(s)
Saved 80 listings to byty.csv
```

First rows of `byty.csv`:  

```text
id,title,price,price_eur,location,url
198548878,"Veľký 3-izb. lukratívny byt priamo v historickom centre, Koš",299 000 €,299000,"Košice, 040 01",https://reality.bazos.sk/inzerat/198548878/...
```

Note: scrapers are brittle. Website HTML changes, and the selectors  
(`div.inzeraty.inzeratyflex`, `h2.nadpis a`, `div.inzeratycena`) must be  
updated when that happens. Also `int | None` type hints require Python 3.10+.  

### Try it yourself

- Extend the parser with data from the detail page (description, seller,  
  views). Remember to visit detail pages politely, not all at once.  
- Save the data to SQLite or load `byty.csv` with pandas and compute the  
  average price by location.  
- Parse `price_eur` into rows where some ads have `Dohodou` or `V texte` -  
  count how many listings have no numeric price.  
- Rewrite the example using BeautifulSoup and compare speed with selectolax.  
- Find a JavaScript-rendered site and scrape it with Playwright.  
