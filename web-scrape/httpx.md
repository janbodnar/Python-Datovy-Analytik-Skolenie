# Creating web requests

## The httpx module

HTTPX is an HTTP client for Python 3, which provides sync and async APIs, and  
support for both HTTP/1.1 and HTTP/2. It has a similar API to the popular  
Python `requests` library.  

```bash
pip install httpx
```

HTTP/2 support is optional and requires the `h2` package:  

```bash
pip install "httpx[http2]"
```

The httpx supports asynchronous web requests. With the combination of httpx  
and asyncio modules and `async` and `await` keywords, we can generate  
asynchronous web requests. This may lead to a considerable increase of  
efficiency in our programs.  

## HTTP

The Hypertext Transfer Protocol (HTTP) is an application protocol for  
distributed, collaborative, hypermedia information systems. HTTP is the  
foundation of data communication for the World Wide Web.  

## Test endpoints

Many examples in this chapter use **https://httpbingo.org**, a maintained  
clone of httpbin. It echoes back requests and can simulate status codes,  
redirects, and delays:  

- `https://httpbingo.org/get` - returns request arguments, headers, and URL as  
  JSON  
- `https://httpbingo.org/headers` - returns request headers  
- `https://httpbingo.org/status/404` - responds with the given status code  
- `https://httpbingo.org/redirect/2` - redirects twice  
- `https://httpbingo.org/delay/1` - responds after 1 second  

For realistic HTML to parse, use the public scraping sandboxes:  

- `https://books.toscrape.com` - an online book store with pagination and  
  detail pages  
- `https://quotes.toscrape.com` - quotes with authors and tags; also has  
  JavaScript versions  

These sites are made for practice. On real websites always check `robots.txt`,  
the terms of service, and limit the request rate.  

## Status code

```python
#!/usr/bin/python

import httpx

r = httpx.head('https://httpbingo.org/get')
print(r.status_code)   # 200
```

The response object also has `reason_phrase`, `headers`, and helper properties  
such as `r.is_success` (status 200-299).  

## GET request

```python
#!/usr/bin/python

import httpx

r = httpx.get('https://httpbingo.org/get')
print(r.status_code)
print(r.text[:200])
```

Use `r.content` for raw bytes (for example images) and `r.text` for decoded  
text. `r.encoding` shows the encoding httpx detected from the `Content-Type`  
header.  

## Async GET request

```python
#!/usr/bin/python

import httpx
import asyncio

async def main():
    async with httpx.AsyncClient() as client:
        r = await client.get('https://httpbingo.org/get')
        print(r.status_code, len(r.text))

asyncio.run(main())
```

## Query params

Pass the query string as a dictionary using `params`. httpx encodes special  
characters for you.  

```python
#!/usr/bin/python

import httpx

payload = {'name': 'John Doe', 'occupation': 'gardener'}
r = httpx.get('https://httpbingo.org/get', params=payload)
print(r.json()['args'])
```

```text
{'name': ['John Doe'], 'occupation': ['gardener']}
```

## JSON responses

Many websites have a JSON API. Use `r.json()` to parse the response directly  
into Python dictionaries and lists.  

```python
#!/usr/bin/python

import httpx

r = httpx.get('https://dummyjson.com/products/1', timeout=10.0)
r.raise_for_status()

product = r.json()
print(product['title'], product['price'])
```

```text
Essence Mascara Lash Princess 9.99
```

## Custom headers

By default httpx sends `User-Agent: python-httpx/x.y`. Some servers block  
requests without a browser-like User-Agent or with an empty one. Use a  
descriptive User-Agent that identifies your script.  

```python
#!/usr/bin/python

import httpx

headers = {
    'User-Agent': 'Python-Data-Analyst-Course/1.0',
    'X-Course': 'web-scraping',
}
r = httpx.get('https://httpbingo.org/headers', headers=headers)
print(r.json()['headers']['User-Agent'])
print(r.json()['headers']['X-Course'])
```

## Status codes and errors

By default httpx does **not** raise an exception for 4xx and 5xx responses.  
Call `raise_for_status()` so a failed request is not silently parsed as an  
empty page.  

```python
#!/usr/bin/python

import httpx

r = httpx.get('https://httpbingo.org/status/404')

try:
    r.raise_for_status()
except httpx.HTTPStatusError as exc:
    print('HTTP error:', exc.response.status_code)

try:
    r = httpx.get('https://nonexistent.invalid')
    r.raise_for_status()
except httpx.RequestError as exc:
    print('Request failed:', type(exc).__name__)
```

`HTTPStatusError` means the server responded with an error status code.  
`RequestError` (for example `ConnectError` or `TimeoutException`) means the  
request itself failed.  

## Redirects and timeouts

Unlike `requests`, httpx does **not** follow redirects by default. Pass  
`follow_redirects=True` when you want the final page. The default timeout is 5  
seconds, which is short for real scraping; set it explicitly.  

```python
#!/usr/bin/python

import httpx

r = httpx.get('https://httpbingo.org/redirect/2')
print(r.status_code, r.headers.get('location'))   # 302 /relative-redirect/1

r = httpx.get('https://httpbingo.org/redirect/2', follow_redirects=True)
print(r.status_code, r.url)                       # 200 https://httpbingo.org/get

try:
    httpx.get('https://httpbingo.org/delay/3', timeout=1.0)
except httpx.TimeoutException as exc:
    print('Timed out:', exc)
```

## Reusing a client

Creating a new client for every request throws away the connection pool and  
repeats the TLS handshake. Create one `Client` (or `AsyncClient`) and reuse  
it. It also lets you set shared `base_url`, headers, and timeout.  

```python
#!/usr/bin/python

import httpx

with httpx.Client(
    base_url='https://httpbingo.org',
    headers={'User-Agent': 'Python-Data-Analyst-Course/1.0'},
    timeout=10.0,
    follow_redirects=True,
) as client:
    r = client.get('/get')
    r.raise_for_status()
    print(r.status_code, r.json()['headers']['User-Agent'])
```

The async version uses the same pattern:  

```python
import asyncio
import httpx

async def main():
    async with httpx.AsyncClient(timeout=10.0) as client:
        r = await client.get('https://httpbingo.org/get')
        r.raise_for_status()
        print(r.status_code)

asyncio.run(main())
```

You can limit connections and enable HTTP/2 on the client:  

```python
import httpx

limits = httpx.Limits(max_connections=10, max_keepalive_connections=5)
client = httpx.AsyncClient(limits=limits, http2=True)  # needs httpx[http2]
```

## Multiple async requests

When fetching many URLs, create one shared `AsyncClient` and limit concurrency  
with `asyncio.Semaphore`. `asyncio.gather(..., return_exceptions=True)`  
returns exceptions as results instead of cancelling the whole batch.  

```python
#!/usr/bin/python

import asyncio
import httpx

urls = [
    'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html',
    'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html',
    'https://books.toscrape.com/catalogue/soumission_998/index.html',
    'https://books.toscrape.com/catalogue/sharp-objects_997/index.html',
    'https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html',
]

async def launch():
    async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
        semaphore = asyncio.Semaphore(3)

        async def get_async(url):
            async with semaphore:
                r = await client.get(url)
                r.raise_for_status()
                return r

        resps = await asyncio.gather(
            *(get_async(url) for url in urls),
            return_exceptions=True,
        )

        for url, resp in zip(urls, resps):
            if isinstance(resp, Exception):
                print('Failed:', url, resp)
            else:
                print(resp.status_code, len(resp.text), url.rsplit('/', 2)[-2])

asyncio.run(launch())
```

Note the difference from the old pattern where `get_async` created its own  
`AsyncClient` for every URL. That works, but it is slower and opens many  
connections.  

## Comparing blocking & non-blocking requests

The `/delay/1` endpoint waits one second before replying. Five requests in a  
row take at least five seconds; with `asyncio.gather` they run at the same  
time and take roughly one second. This simulates network latency from real  
servers.  

Sync example:  

```python
#!/usr/bin/python

import httpx
import time

urls = [f'https://httpbingo.org/delay/1?i={i}' for i in range(5)]

start_time = time.monotonic()

for url in urls:
    r = httpx.get(url, timeout=10.0)
    print(r.status_code)

print(f'Elapsed: {time.monotonic() - start_time:.2f}s')
```

Async example:  

```python
#!/usr/bin/python

import asyncio
import httpx
import time

urls = [f'https://httpbingo.org/delay/1?i={i}' for i in range(5)]

async def launch():
    async with httpx.AsyncClient(timeout=10.0) as client:
        resps = await asyncio.gather(*(client.get(url) for url in urls))
        for resp in resps:
            print(resp.status_code)

start_time = time.monotonic()
asyncio.run(launch())
print(f'Elapsed: {time.monotonic() - start_time:.2f}s')
```

Async is not a license to send unlimited parallel requests. Most servers  
(including Bazos) will rate-limit or block you. Use a semaphore and a small  
delay between batches, as shown in the main README example.  

## Streaming and downloading files

For large responses, use streaming so the whole body is not loaded into memory  
at once.  

```python
#!/usr/bin/python

import httpx

with httpx.stream('GET', 'https://httpbingo.org/stream/3', timeout=10.0) as r:
    r.raise_for_status()
    for line in r.iter_lines():
        print(line[:80])
```

To download a file, write chunks with `iter_bytes()`:  

```python
with httpx.stream('GET', 'https://example.com/large-file.zip') as r:
    r.raise_for_status()
    with open('large-file.zip', 'wb') as f:
        for chunk in r.iter_bytes():
            f.write(chunk)
```

## Retries

`httpx` can retry failed connections at the transport level:  

```python
import httpx

transport = httpx.HTTPTransport(retries=3)
with httpx.Client(transport=transport, timeout=10.0) as client:
    r = client.get('https://httpbingo.org/get')
```

Transport retries only cover connection errors, not HTTP 429/5xx responses.  
For retrying on status codes with exponential backoff, use the `tenacity`  
library:  

```bash
pip install tenacity
```

```python
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10), reraise=True)
def fetch(url):
    r = httpx.get(url, timeout=10.0)
    r.raise_for_status()
    return r
```

In real scrapers, retry only temporary errors (timeouts, 429, 5xx) and do not  
retry a 404 forever.  

## Common exceptions

| Exception | When it happens |
| --- | --- |
| `httpx.HTTPStatusError` | `raise_for_status()` received a 4xx/5xx response |
| `httpx.TimeoutException` | request or response took longer than `timeout` |
| `httpx.ConnectError` | DNS failure or connection refused |
| `httpx.RequestError` | base class for transport-level failures |

All of them inherit from `httpx.HTTPError`, so a single `except  
httpx.HTTPError` catches both status and request errors.  

## Etiquette

- Identify your scraper with a descriptive `User-Agent`.  
- Check `robots.txt` and the site's terms of service.  
- Keep concurrency low and add delays between batches.  
- Cache responses to disk while developing the parser so you do not re-fetch  
  the same pages repeatedly.  
- Prefer an official API when one exists.  
