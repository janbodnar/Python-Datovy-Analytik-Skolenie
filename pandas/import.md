# Import and export data  

Pandas can read data from many sources: CSV and Excel files, JSON, XML, HTML  
tables, SQL databases, and web APIs. It can also write results back to files and  
databases.  

This article starts with local files (no internet needed), then shows databases  
and web APIs. Run all examples from the project root. Some examples write output  
files into the current directory; the filenames are chosen so they do not  
overwrite your input data.  

## Optional libraries  

Install the extra libraries for the sections you need:  

```bash  
pip install openpyxl lxml html5lib beautifulsoup4 requests  
pip install sqlalchemy psycopg2-binary python-decouple yfinance  
```  

| Task | Library |  
|---|---|  
| Excel `.xlsx` | `openpyxl` |  
| XML and HTML | `lxml` (and `html5lib` / `beautifulsoup4` as alternatives) |  
| HTTP requests | `requests` |  
| PostgreSQL | `sqlalchemy`, `psycopg2-binary` (and `python-decouple` for `.env`) |  
| Yahoo Finance | `yfinance` |  

## CSV to DataFrame  

`pd.read_csv` reads a CSV file into a DataFrame. Use `head()` to check the result.  

```python  
import pandas as pd  

df = pd.read_csv('data/users.csv')  
print(df.head())  
```  

Useful `read_csv` options:  

- `sep=';'` for semicolon-separated files,  
- `usecols=['id', 'first_name']` to read only some columns,  
- `nrows=100` to read only the first 100 rows,  
- `dtype={'salary': float}` to force a column type.  

To save a DataFrame to CSV, use `to_csv`. `index=False` prevents writing the row  
numbers as an extra column.  

```python  
import pandas as pd  

df = pd.read_csv('data/users.csv')  
df.to_csv('users_out.csv', index=False)  

print(pd.read_csv('users_out.csv').head())  
```  

## Excel to DataFrame  

`pd.read_excel` reads an Excel sheet. It needs the `openpyxl` package.  

```python  
import pandas as pd  

df = pd.read_excel('data/users.xlsx')  
print(df.head())  
```  

Use `sheet_name='Sheet1'` (or a sheet name) to choose a sheet. By default Pandas  
reads the first sheet.  

## JSON to DataFrame  

JSON is very common on the web. The file `data/users.json` looks like this:  

```json  
{  
  "users": [  
    {"id": 1, "first_name": "Robert", "last_name": "Brown", "occupation": "programmer", "salary": 5200},  
    {"id": 2, "first_name": "Pamela", "last_name": "Kyle", "occupation": "writer", "salary": 4100}  
  ]  
}  
```  

There is an outer dictionary with the key `"users"`, and inside it a list of  
user objects. `pd.read_json` reads the file, but because of the outer key it  
creates a DataFrame with one column named `users`. `pd.json_normalize` flattens  
the list of dictionaries into proper rows and columns.  

```python  
import pandas as pd  

df_json = pd.read_json('data/users.json')  
print(df_json)  
print(df_json.columns)  

# Flatten the list of user dictionaries into a table  
users = pd.json_normalize(df_json['users'])  
print(users)  
```  

### JSON from a web API with requests  

For data from the internet, use `requests` to download it. Always pass a  
`timeout`, check the HTTP status with `raise_for_status()`, and handle network  
errors with `try/except`.  

```python  
import pandas as pd  
import requests  

url = 'https://jsonplaceholder.typicode.com/users'  

try:  
    response = requests.get(url, timeout=15)  
    response.raise_for_status()  # error for 4xx/5xx status codes  
    payload = response.json()  
except requests.RequestException as exc:  
    raise SystemExit(f'Could not download JSON: {exc}')  

# The API returns a list of user dictionaries  
df = pd.json_normalize(payload)  
print(df[['id', 'name', 'email']].head())  
```  

This example needs an internet connection. If the network is unavailable, the  
script stops with a clear message instead of hanging or crashing later.  

## XML to DataFrame  

`pd.read_xml` reads XML into a DataFrame. It needs an XML parser such as `lxml`.  
The file `data/users.xml` has a `<users>` root and one `<user>` element per row.  

```python  
import pandas as pd  

df = pd.read_xml('data/users.xml')  
print(df)  
```  

Pandas turns each repeated child element (`<user>`) into a row and each nested  
tag into a column. The columns are:  
`id`, `first_name`, `last_name`, `occupation`, `salary`.  

## HTML table to DataFrame  

`pd.read_html` finds `<table>` elements in an HTML page or file and returns a  
**list of DataFrames** — one DataFrame per table. Select the table you want with  
an index, for example `[0]` for the first table. It also works with a URL.  

```python  
import pandas as pd  

tables = pd.read_html('data/users.html')  
print(len(tables))   # number of tables found  

df = tables[0]  
print(df)  
```  

## CSV to Excel  

Read a CSV and write it to Excel with `to_excel`. This needs `openpyxl`.  
`index=False` avoids an extra index column in the spreadsheet.  

```python  
import pandas as pd  

df = pd.read_csv('data/users.csv')  

# Save to a new Excel file (do not overwrite the input data/users.xlsx)  
df.to_excel('users_out.xlsx', index=False, sheet_name='Users')  

print('Data inserted successfully.')  
print(pd.read_excel('users_out.xlsx').head())  
```  

## CSV to SQLite  

SQLite is a small file-based database that is part of the Python standard  
library (`sqlite3`), so no server is needed. `to_sql` writes a DataFrame into a  
table. With `if_exists='replace'`, an existing table with the same name is  
replaced.  

```python  
import sqlite3  
import pandas as pd  

df = pd.read_csv('data/users.csv')  

# Connect (or create) the database file  
con = sqlite3.connect('users.db')  

# Write the DataFrame to the users table  
df.to_sql('users', con, if_exists='replace', index=False)  

# Read it back to verify  
result = pd.read_sql_query('SELECT * FROM users', con)  
con.close()  

print(result)  
```  

- `sqlite3.connect('users.db')` opens or creates the database file.  
- `to_sql(..., index=False)` does not write the DataFrame index as a column.  
- `pd.read_sql_query(...)` runs a SQL query and returns a DataFrame.  
- `con.close()` closes the connection when we are done.  

## PostgreSQL to DataFrame  

PostgreSQL is a database server. The examples below need a running PostgreSQL server  
and the `sqlalchemy` and `psycopg` packages:

```
pip install sqlalchemy "psycopg[binary]"
```

- **Package name:** psycopg 3 is installed as `psycopg`, not `psycopg3`. The `[binary]` extra installs   
  the precompiled build, so it does the same job `psycopg2-binary` did. Keep the quotes around it, because  
  some shells (zsh, for example) treat the square brackets as special characters.  
- **Connection URLs:** if your examples include them, change them too. In SQLAlchemy, `postgresql://...`  
  still uses psycopg2 by default, so psycopg 3 needs `postgresql+psycopg://user:password@localhost/dbname`.  

Replace the connection details with your own. Never commit real passwords to   
version control.  

```python  
from sqlalchemy import create_engine  
import pandas as pd  

# Replace CHANGE_ME with your password and adjust host/database  
connection_string = 'postgresql+psycopg://postgres:admin@localhost/testdb'  
engine = create_engine(connection_string)  

query = 'SELECT * FROM countries'  

with engine.connect() as connection:  
    df = pd.read_sql_query(query, connection)  

print(df.head())
```  

A safer way for real projects is to keep the connection string in a `.env` file  
(never commit `.env` to git) and read it with `python-decouple`.  

The `.env` file:  

```text  
DATABASE_URL = 'postgresql+psycopg://postgres:admin@localhost/testdb'
```  

The Python code:  

```python  
from decouple import config  
from sqlalchemy import create_engine  
import pandas as pd  

connection_string = config('DATABASE_URL')  
engine = create_engine(connection_string)  

query = 'SELECT * FROM countries'  

with engine.connect() as connection:  
    df = pd.read_sql_query(query, connection)  

print(df.head(15).to_string(index=False)) 
```  

These PostgreSQL examples cannot run without a configured database. They show  
the pattern; for local practice the SQLite example above works out of the box.  

## Stocks from Yahoo Finance  

`yfinance` downloads stock market data. This example fetches one year of Apple  
daily prices. It needs internet access and `pip install yfinance`.  

```python  
import pandas as pd  
import yfinance as yf  

symbol = 'AAPL'  

try:  
    ticker = yf.Ticker(symbol)  
    df = ticker.history(period='1y')  
except Exception as exc:  
    raise SystemExit(f'Could not download stock data: {exc}')  

if df.empty:  
    raise SystemExit(f'No data returned for {symbol}')  

# Keep only the date part in the index  
df.index = df.index.date  

print(df.head())  
```  

## BTC from Binance  

The Binance public API returns recent BTC/USDT candlesticks. Some regions block  
Binance, so the example uses a timeout and a clear error message. Values from  
the API are converted with `pd.to_numeric`, and the timestamp is converted from  
milliseconds to a real datetime.  

```python  
import pandas as pd  
import requests  

url = 'https://api.binance.com/api/v3/klines'  
params = {  
    'symbol': 'BTCUSDT',  
    'interval': '1d',   # one candle per day  
    'limit': 30,        # last 30 candles  
}  

try:  
    response = requests.get(url, params=params, timeout=15)  
    response.raise_for_status()  
    data = response.json()  
except requests.RequestException as exc:  
    raise SystemExit(f'Could not download data from Binance: {exc}')  

columns = [  
    'open_time', 'open', 'high', 'low', 'close', 'volume', 'close_time',  
    'quote_asset_volume', 'number_of_trades', 'taker_buy_base_volume',  
    'taker_buy_quote_volume', 'ignore',  
]  
df = pd.DataFrame(data, columns=columns)  

# Binance returns numbers as strings in JSON; convert them  
for column in ['open', 'high', 'low', 'close', 'volume']:  
    df[column] = pd.to_numeric(df[column])  

# Convert milliseconds since 1970 to a datetime index  
df['open_time'] = pd.to_datetime(df['open_time'], unit='ms')  
df = df.set_index('open_time')  

print(df[['open', 'high', 'low', 'close', 'volume']].head())  
```  

## Quick summary  

- Local files: `read_csv`, `read_excel`, `read_json`, `read_xml`, `read_html`.  
- Table from HTML: `read_html` returns a list, choose `[0]` for the first table.  
- Save data: `to_csv`, `to_excel`, `to_sql` — usually with `index=False`.  
- Web requests: use `requests.get(url, timeout=...)`, call `raise_for_status()`,  
  and catch `requests.RequestException`.  
- Binance/API values may be strings; convert them with `pd.to_numeric`.  
- Databases: SQLite uses `sqlite3.connect`; PostgreSQL uses a connection string  
  through SQLAlchemy. Keep passwords in environment variables, not in code.  
