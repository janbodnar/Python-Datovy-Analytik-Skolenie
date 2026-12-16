# Finplot  

**finplot** is a Python library for fast, interactive financial charts. It is  
built for candlestick charts, moving averages, volume panels, and similar  
trading analysis.  

finplot opens a desktop window (it uses Qt), so it is best for running locally  
in a script, not inside a web app or Jupyter notebook. It works great with  
`yfinance` (stock data) and `requests` (cryptocurrency data).  

## Install  

```bash  
pip install finplot yfinance requests pandas  
```  

If importing `finplot` fails because no Qt library is found, install a Qt  
binding as well, for example:  

```bash  
pip install PyQt5  
```  

The examples download data from the internet (`yfinance` and a public Bitstamp  
API), so you need an internet connection.  

## finplot & yfinance  

This example downloads one year of Apple daily stock prices and draws a  
candlestick chart.  

```python  
import finplot as fplt  
import pandas as pd  
import yfinance as yf  

# Download about one year of daily AAPL data  
df = yf.download('AAPL', period='1y', interval='1d', auto_adjust=False)  

if df.empty:  
    raise SystemExit('No data downloaded. Check your internet connection.')  

# Some yfinance versions return two-level column names such as  
# ('Open', 'AAPL'). Keep only the first level: Open, High, Low, Close, Volume.  
if isinstance(df.columns, pd.MultiIndex):  
    df.columns = df.columns.get_level_values(0)  

print(df.head())  

# finplot's candlestick_ochl expects columns in this order:  
# open, close, high, low  
fplt.candlestick_ochl(df[['Open', 'Close', 'High', 'Low']])  
fplt.show()  
```  

Why does `yfinance` return messy column names? Because it can download several  
tickers at once, and then it needs two levels: the price type and the ticker  
symbol. The `isinstance(df.columns, pd.MultiIndex)` check keeps the code working  
with both old and new versions of `yfinance`.  

> **Note:** We use `period='1y'` instead of fixed start/end dates so the example  
> always shows recent data and does not become outdated.  

## Load from CSV  

You can also plot data from a CSV file. This example reads a small Apple finance  
dataset from the internet.  

```python  
import pandas as pd  
import finplot as fplt  

df = pd.read_csv(  
    'https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv'  
)  

# The CSV has a Date column. Convert it to real dates and use it as the index.  
df['Date'] = pd.to_datetime(df['Date'])  
df.set_index('Date', inplace=True)  

# Order of columns for candlestick_ochl: open, close, high, low  
fplt.candlestick_ochl(df[['AAPL.Open', 'AAPL.Close', 'AAPL.High', 'AAPL.Low']])  
fplt.show()  
```  

## Dark theme  

finplot lets you set colors through module-level variables. Set them **before**  
creating the plot, because finplot reads them when it draws the chart.  

```python  
import finplot as fplt  
import pandas as pd  
import yfinance as yf  

df = yf.download('MSFT', period='1y', interval='1d', auto_adjust=False)  
if isinstance(df.columns, pd.MultiIndex):  
    df.columns = df.columns.get_level_values(0)  

# Dark background and light text  
w = fplt.foreground = '#eef'  
b = fplt.background = fplt.odd_plot_background = '#181a1b'  

# Green for rising candles and volume, dark red for falling ones  
fplt.candle_bull_color = fplt.volume_bull_color = '#352'  
fplt.candle_bull_body_color = fplt.volume_bull_body_color = '#352'  
fplt.candle_bear_color = fplt.volume_bear_color = '#810'  
fplt.cross_hair_color = w + 'a'  

fplt.candlestick_ochl(df[['Open', 'Close', 'High', 'Low']])  
fplt.show()  
```  

Color codes use the usual hex format `'#RRGGBB'`. `'#eef'` is a short form of  
`'#eeefff'` (a very light blue-white), and adding `'a'` makes the crosshair  
semi-transparent.  

## Create a grid  

Use `fplt.create_plot(...)` when you want to configure the plot before drawing.  
Here we create one axes and enable the axes, grid, and crosshair.  

```python  
import finplot as fplt  
import pandas as pd  
import yfinance as yf  

df = yf.download('MSFT', period='1y', interval='1d', auto_adjust=False)  
if isinstance(df.columns, pd.MultiIndex):  
    df.columns = df.columns.get_level_values(0)  

# Dark theme settings must be set before creating the plot  
w = fplt.foreground = '#eef'  
b = fplt.background = fplt.odd_plot_background = '#181a1b'  
fplt.candle_bull_color = fplt.volume_bull_color = '#352'  
fplt.candle_bull_body_color = fplt.volume_bull_body_color = '#352'  
fplt.candle_bear_color = fplt.volume_bear_color = '#810'  
fplt.cross_hair_color = w + 'a'  

ax = fplt.create_plot('MSFT with grid')  
ax.set_visible(crosshair=True, xaxis=True, yaxis=True, xgrid=True, ygrid=True)  

fplt.candlestick_ochl(df[['Open', 'Close', 'High', 'Low']], ax=ax)  
fplt.show()  
```  

The `ax=ax` argument tells finplot which subplot to draw into. This becomes  
important when a figure has more than one panel.  

## Volume and moving average  

This example combines three common trading visuals:  

1. **Candlesticks** — price movement.  
2. **Volume** — how many shares were traded, shown as an overlay at the bottom  
   of the price chart.  
3. **Moving average (SMA 20)** — the average of the last 20 closing prices,  
   drawn as a smooth line over the candles.  

```python  
import finplot as fplt  
import pandas as pd  
import yfinance as yf  

df = yf.download('MSFT', period='1y', interval='1d', auto_adjust=False)  
if isinstance(df.columns, pd.MultiIndex):  
    df.columns = df.columns.get_level_values(0)  

# Create the main price plot  
ax = fplt.create_plot('MSFT with volume and SMA 20')  

# Price candles  
fplt.candlestick_ochl(df[['Open', 'Close', 'High', 'Low']], ax=ax)  

# 20-day simple moving average of the closing price  
sma_20 = df['Close'].rolling(window=20).mean()  
fplt.plot(sma_20, ax=ax, color='#f0a', width=2, legend='SMA 20')  

# Volume overlay: volume_ocv expects open, close, volume columns  
volume_ax = ax.overlay(scale=0.2)  # overlay bottom 20% of the price chart  
fplt.volume_ocv(df[['Open', 'Close', 'Volume']], ax=volume_ax)  

fplt.show()  
```  

How to read this:  

- `df['Close'].rolling(window=20).mean()` calculates the average close over the  
  last 20 days. The first 19 values are empty (`NaN`) because there are not yet  
  20 days to average.  
- `ax.overlay(scale=0.2)` creates a smaller axes on top of the bottom part of  
  the main chart. It shares the same x axis (time).  
- `volume_ocv` needs three columns in this order: open, close, volume.  

## Long-term BTC  

This example downloads the whole Bitcoin price history in USD from Bitstamp,  
plots it with a logarithmic y axis, and draws a vertical dashed line at the  
start of every month. On a logarithmic scale, equal percentage changes have  
equal visual height, which is useful for assets that grew from a few dollars to  
tens of thousands.  

```python  
from datetime import date  
import finplot as fplt  
import pandas as pd  
import requests  

# Today's date in the format YYYY-MM-DD  
now = date.today().strftime('%Y-%m-%d')  

url = (  
    'https://www.bitstamp.net/api-internal/tradeview/price-history/BTC/USD/'  
    '?step=86400'  # one point per day (86400 seconds)  
    '&start_datetime=2011-08-18T00:00:00.000Z'  
    f'&end_datetime={now}T00:00:00.000Z'  
)  

try:  
    response = requests.get(url, timeout=30)  
    response.raise_for_status()  
    payload = response.json()  
except requests.RequestException as exc:  
    raise SystemExit(  
        f'Could not download BTC price history: {exc}\n'  
        'Check your internet connection or try again later.'  
    )  

# Build a DataFrame, convert numbers, and use timestamp as the index  
df = (  
    pd.DataFrame(payload['data'])  
    .astype({'timestamp': int, 'open': float, 'close': float, 'high': float, 'low': float})  
    .set_index('timestamp')  
)  

# Plot price on a logarithmic scale  
fplt.create_plot(f'Bitcoin 2011-{now[:4]}', yscale='log')  

# Columns must be in open, close, high, low order  
price_columns = ['open', 'close', 'high', 'low']  
fplt.candlestick_ochl(df[price_columns])  

# Draw a vertical dashed line at the start of each month  
months = pd.to_datetime(df.index, unit='s').strftime('%m')  
last_month = ''  
for x, (month, price) in enumerate(zip(months, df['close'])):  
    if month != last_month:  
        fplt.add_line((x - 0.5, price * 0.5), (x - 0.5, price * 2), color='#bbb', style='--')  
    last_month = month  

fplt.show()  
```  

What the monthly separator loop does:  

- `pd.to_datetime(df.index, unit='s')` converts Unix timestamps in seconds to  
  real dates.  
- `.strftime('%m')` extracts the month as text (`'01'`, `'02'`, ...).  
- We keep the previous month in `last_month`. When the month changes, we draw  
  one vertical line from half the current price to double the current price.  
  On a log scale that looks like a line across the visible chart.  
- `x` is the candle index, so `x - 0.5` places the line between two candles.  

> **Tip:** This example depends on an external API that can change or be  
> blocked. If the request fails, check the URL in a browser or use `yfinance`  
> for another data source.  

## Quick summary  

- `fplt.candlestick_ochl(df[['Open', 'Close', 'High', 'Low']])` draws daily  
  candles. The column order is open, close, high, low.  
- `fplt.plot(...)` draws lines such as moving averages.  
- `fplt.volume_ocv(...)` draws volume; use `ax.overlay(...)` to place it inside  
  the price plot.  
- Set colors and theme variables before creating the plot.  
- `fplt.create_plot(...)` gives you an axes object you can configure and pass to  
  drawing functions with `ax=...`.  
- `fplt.show()` blocks until you close the chart window.  
