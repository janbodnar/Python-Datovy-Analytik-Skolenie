# Browser automation with Playwright

Some websites render their content with JavaScript. A plain `httpx.get()`  
downloads only the initial HTML skeleton; the actual data is loaded later by  
scripts in the browser. Other pages need clicks, logins, or scrolling to  
reveal the data.  

Playwright drives a real browser (Chromium, Firefox, or WebKit) from Python,  
including its JavaScript engine. Use it when `httpx` cannot see the data or  
when you need to interact with the page. It is much slower and heavier than  
`httpx`, so try the API or plain HTTP first, and reach for Playwright only  
when needed.  

## Installation

```bash
pip install playwright
playwright install chromium
```

The first command installs the Python package; the second downloads the  
Chromium browser (about 150 MB). Use `playwright install firefox` or  
`playwright install webkit` for the other browsers.  

## How it works

1. Start the Playwright context (`sync_playwright` or `async_playwright`).  
2. Launch a browser and open a page.  
3. Navigate with `page.goto(url)`.  
4. Wait for the content, interact with it, extract data.  
5. Close the browser.  

## First script

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('https://quotes.toscrape.com/')
    print(page.title())
    browser.close()
```

```text
Quotes to Scrape
```

## Why httpx sometimes is not enough

Quotes to Scrape has a JavaScript version at  
`https://quotes.toscrape.com/js/`. With `httpx` you get the HTML before the  
quotes are rendered:  

```python
import httpx
from selectolax.lexbor import LexborHTMLParser

r = httpx.get('https://quotes.toscrape.com/js/', timeout=10.0)
tree = LexborHTMLParser(r.text)
print(len(tree.css('.quote')))   # 0 - data is inserted by JavaScript
```

Playwright waits for the browser to execute the scripts:  

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('https://quotes.toscrape.com/js/')
    page.wait_for_selector('.quote')
    print(page.locator('.quote').count())   # 10
    browser.close()
```

The easiest way to find out whether a page is client-rendered: open it in a  
browser, right-click -> **View Page Source**, and search for the data. If it  
is not in the raw HTML, it is rendered by JavaScript.  

## Extracting data with locators

Locators are Playwright's way of finding elements. They automatically wait for  
the element to appear, which avoids most timing problems. Use `.nth(i)` to  
access an item from the collection, `inner_text()` for visible text, and  
`get_attribute()` for attributes.  

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('https://quotes.toscrape.com/js/')
    page.wait_for_selector('.quote')

    quotes = page.locator('.quote')
    for i in range(quotes.count()):
        quote = quotes.nth(i)
        print({
            'text': quote.locator('.text').inner_text(),
            'author': quote.locator('.author').inner_text(),
            'tags': quote.locator('.tag').all_inner_texts(),
        })

    browser.close()
```

```text
{'text': '“The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.”', 'author': 'Albert Einstein', 'tags': ['change', 'deep-thoughts', 'thinking', 'world']}
...
```

Common locator methods:  

- `page.locator('css.selector')` - CSS selector  
- `page.get_by_role('button', name='Login')` - accessible role and name  
- `page.get_by_text('Load more')` - visible text  
- `page.get_by_placeholder('Username')` - form field by placeholder  
- `.count()`, `.nth(i)`, `.first`, `.last` - pick elements  
- `.inner_text()`, `.inner_html()`, `.get_attribute('href')` - read data  

## Reusing selectolax on rendered HTML

Once Playwright has rendered the page, `page.content()` returns the full DOM  
as HTML. You can pass it to selectolax and reuse the same parsing style from  
`selectolax.md`.  

```python
from playwright.sync_api import sync_playwright
from selectolax.lexbor import LexborHTMLParser

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('https://quotes.toscrape.com/js/')
    page.wait_for_selector('.quote')

    tree = LexborHTMLParser(page.content())
    for quote in tree.css('.quote')[:3]:
        author = quote.css_first('.author').text(strip=True)
        text = quote.css_first('.text').text(strip=True)
        print(author, '|', text[:60])

    browser.close()
```

This mixes the two approaches: Playwright executes JavaScript, selectolax does  
the fast parsing.  

## Forms and login

A typical login flow: fill the fields, click the button, wait for navigation,  
then extract the protected page. Saucedemo is a public demo shop made for  
automation practice. Its published test accounts are `standard_user` and  
`secret_sauce`.  

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    page.goto('https://www.saucedemo.com/')
    page.get_by_placeholder('Username').fill('standard_user')
    page.get_by_placeholder('Password').fill('secret_sauce')
    page.get_by_role('button', name='Login').click()

    page.wait_for_url('**/inventory.html')
    page.wait_for_selector('.inventory_item')

    items = page.locator('.inventory_item')
    print('items:', items.count())
    for i in range(items.count()):
        item = items.nth(i)
        print(
            item.locator('.inventory_item_name').inner_text(),
            '|',
            item.locator('.inventory_item_price').inner_text(),
        )

    browser.close()
```

```text
items: 6
Sauce Labs Backpack | $29.99
Sauce Labs Bike Light | $9.99
...
```

Playwright fills fields and clicks like a real user. It also triggers the same  
JavaScript event handlers, so the app behaves as expected.  

## Infinite scrolling

Some sites load more items when you scroll down. Scroll the window and wait  
until the number of items stops growing.  

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('https://quotes.toscrape.com/scroll')
    page.wait_for_selector('.quote')

    previous = 0
    while True:
        count = page.locator('.quote').count()
        if count == previous:
            break
        previous = count
        page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
        page.wait_for_timeout(600)

    print('loaded quotes:', page.locator('.quote').count())   # 100
    browser.close()
```

## Waiting and assertions

- `page.wait_for_selector('.quote')` - wait until an element exists  
- `page.wait_for_url('**/inventory.html')` - wait until the URL matches  
- `page.wait_for_timeout(500)` - fixed sleep in milliseconds (use sparingly)  
- `expect(locator)` - retrying assertions for testing:  

```python
from playwright.sync_api import expect

# on https://quotes.toscrape.com/js/ after waiting for .quote
expect(page.locator('.quote')).to_have_count(10)
expect(page.locator('.quote .author').first).to_contain_text('Einstein')
```

`page.goto(url, wait_until='networkidle')` waits until there are no network  
connections for 500 ms. It is convenient for quick scripts but can be flaky on  
pages with analytics or polling; waiting for a specific selector is usually  
more reliable.  

## Reading JSON from network requests

Modern sites often fetch data as JSON in the background. Instead of scraping  
HTML, you can wait for that response and read its JSON directly. Open the  
browser **Network** tab (filter by Fetch/XHR) to discover the URL, then use  
`expect_response`:  

```python
with page.expect_response(lambda r: '/api/products' in r.url) as response_info:
    page.get_by_role('button', name='Load more').click()

data = response_info.value.json()
print(data['items'][0])
```

This gives you structured data and is usually more stable than HTML parsing.  

## Async API

The async API mirrors the sync one with `async`/`await`. Use it when you need  
to run several Playwright pages or combine it with `httpx` in the same async  
program.  

```python
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('https://quotes.toscrape.com/js/')
        await page.wait_for_selector('.quote')
        print(await page.locator('.quote').count())
        await browser.close()

asyncio.run(main())
```

## Screenshots and debugging

```python
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=300)
    page = browser.new_page()
    page.goto('https://quotes.toscrape.com/js/')
    page.wait_for_selector('.quote')
    page.screenshot(path='quotes.png', full_page=True)
    browser.close()
```

- `headless=False` shows the browser window so you can see what happens.  
- `slow_mo=300` adds a 300 ms pause after each action.  
- `page.pause()` opens the Playwright Inspector and freezes the script.  
- `playwright codegen https://quotes.toscrape.com/` opens a browser and  
  records your clicks into Python code - great for discovering selectors.  

## Speed tip: skip images and stylesheets

You only need HTML, so block resources that do not affect the data.  

```python
def block_assets(route):
    if route.request.resource_type in {'image', 'stylesheet', 'font', 'media'}:
        route.abort()
    else:
        route.continue_()

page.route('**/*', block_assets)
page.goto('https://quotes.toscrape.com/js/')
```

## Playwright vs httpx

| | httpx | Playwright |
| --- | --- | --- |
| Speed | Very fast | Slow (starts a browser) |
| Memory | Low | High |
| Runs JavaScript | No | Yes |
| Login, clicks, scrolling | No | Yes |
| Good for | APIs, static HTML | JS-rendered pages, interactions |

A practical workflow: try `httpx` first, inspect the page source and network  
tab, and move to Playwright only when necessary. When you do not need  
interaction, sending the URL directly to httpx with the right headers is much  
cheaper for both you and the server.  

## Etiquette

Browser automation is not an excuse to bypass rate limits or captchas. Respect  
`robots.txt`, terms of service, and other users. Add delays between page loads  
and keep the number of pages small while learning.  
