# Plotly  

**Plotly** is a Python library for creating **interactive** charts. Unlike a  
Matplotlib PNG image, a Plotly chart can be zoomed, panned, and inspected by  
hovering over data points. Plotly charts run in a web browser, in Jupyter  
notebooks, and inside dashboards (for example, Streamlit or Dash).  

Plotly is widely used for data analysis, data visualization, and machine  
learning dashboards.  

## Install  

```bash  
pip install plotly pandas requests  
```  

Plotly has two main ways to build charts:  

- **`plotly.express` (usually imported as `px`)** — a high-level, quick API.  
  You pass a DataFrame and column names, and Plotly builds the chart.  
- **`plotly.graph_objects` (usually imported as `go`)** — a lower-level API  
  where you control every trace and layout option. We use it for candlestick  
  charts.  

Most examples in this file use `plotly.express` because it is easier to read  
and learn first.  

## Key features  

1. **Interactivity** — hover, zoom, pan, and toggle traces on and off.  
2. **Integration** — works with Pandas DataFrames and common data science tools.  
3. **Versatility** — line, scatter, bar, pie, treemap, histogram, box plot,  
   heatmap, 3D charts, candlestick charts, and more.  
4. **Customizability** — layouts, colors, templates, axes, legends, and  
   annotations can all be changed.  
5. **Ease of use** — a few lines of `plotly.express` often replace a lot of  
   Matplotlib code.  

## Basic line chart  

```python  
import pandas as pd  
import plotly.express as px  

# Small sample dataset  
data = {  
    'Year': [2010, 2011, 2012, 2013, 2014],  
    'Sales': [100, 200, 300, 400, 500],  
}  
df = pd.DataFrame(data)  

# Create a line chart  
fig = px.line(df, x='Year', y='Sales', title='Sales Over Time')  

# Show the interactive chart  
fig.show()  
```  

`fig.show()` opens the chart in your browser (or displays it in a notebook). If  
you are in a script and want a file you can keep, see  
[Saving and styling Plotly charts](#saving-and-styling-plotly-charts) below.  

## Loading the example data  

Several examples below use `data/products.csv`. Run them from the project root so  
the path works. The file has these columns:  

`id`, `product_name`, `category`, `unit_price`, `units_in_stock`  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
print(df.head())  
```  

> **A note about `Decimal`:** Money is sometimes calculated with Python's  
> `Decimal` type to avoid rounding errors. Do the money calculation with  
> `Decimal` if you need exact precision, but convert the final values to normal  
> floats before plotting with Plotly (`series.astype(float)`). Plotly sends  
> numbers to the browser as JSON numbers; `Decimal` objects are not JSON  
> numbers and can be treated as text categories or cause errors. For these  
> simple charts the CSV already contains floats, so we just use them directly.  

## Average unit price by category — bar chart  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

# Group by category and calculate the average unit price  
avg_unit_price = (  
    df.groupby('category', as_index=False)['unit_price']  
    .mean()  
    .sort_values('unit_price', ascending=False)  
)  

fig = px.bar(  
    avg_unit_price,  
    x='category',  
    y='unit_price',  
    title='Average Unit Price by Category',  
    labels={'unit_price': 'Average Unit Price ($)', 'category': 'Category'},  
    color='unit_price',  
    color_continuous_scale='Viridis',  
    text_auto='.2f',  # write the value on each bar, rounded to 2 decimals  
)  

fig.show()  
```  

`as_index=False` keeps `category` as a normal column after `groupby`, which is  
handy for Plotly because we can refer to it by name in `x='category'`.  

## Top 15 products by units in stock — bar chart  

A bar chart is usually better than a line chart for separate categories such as  
product names. A line chart suggests a continuous order, but products have no  
natural order from left to right.  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

# Take the 15 products with the highest stock  
top_products = df.sort_values('units_in_stock', ascending=False).head(15)  

fig = px.bar(  
    top_products,  
    x='product_name',  
    y='units_in_stock',  
    title='Top 15 Products by Units in Stock',  
    labels={'product_name': 'Product Name', 'units_in_stock': 'Units in Stock'},  
)  

# Rotate the product names so they are readable  
fig.update_layout(xaxis_tickangle=-45)  

fig.show()  
```  

## Total units in stock by category — pie chart  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

total_units = df.groupby('category', as_index=False)['units_in_stock'].sum()  

fig = px.pie(  
    total_units,  
    values='units_in_stock',  
    names='category',  
    title='Distribution of Total Units in Stock by Category',  
    color_discrete_sequence=px.colors.sequential.RdBu,  
)  

fig.show()  
```  

## Products by category and units in stock — treemap  

A **treemap** shows a hierarchy as nested rectangles. The area of each rectangle  
represents a value. Here the outer rectangles are categories and the inner  
rectangles are products.  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

fig = px.treemap(  
    df,  
    path=['category', 'product_name'],  
    values='units_in_stock',  
    color='unit_price',  
    color_continuous_scale='Blues',  
    title='Hierarchical View of Products by Category and Units in Stock',  
)  

fig.show()  
```  

`path=['category', 'product_name']` tells Plotly that `product_name` is inside  
`category`. `values` sets the rectangle sizes, and `color='unit_price'` adds a  
second piece of information through color.  

## Unit price vs units in stock — scatter chart  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

fig = px.scatter(  
    df,  
    x='unit_price',  
    y='units_in_stock',  
    size='units_in_stock',  # bigger marker for products with more stock  
    color='category',  
    hover_name='product_name',  # show product name when hovering  
    title='Unit Price vs Units in Stock',  
    labels={'unit_price': 'Unit Price ($)', 'units_in_stock': 'Units in Stock'},  
)  

fig.show()  
```  

Hover over a dot to see the product name — this is something a static Matplotlib  
image cannot do.  

## Histogram — distribution of unit prices  

A histogram shows how a numeric variable is distributed across bins.  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

fig = px.histogram(  
    df,  
    x='unit_price',  
    nbins=20,  
    title='Distribution of Unit Prices',  
    labels={'unit_price': 'Unit Price ($)'},  
    marginal='box',  # add a small box plot above the histogram  
)  

fig.show()  
```  

## Box plot — units in stock by category  

A box plot compares distributions between categories: median, quartiles, and  
outliers. `points='all'` also shows every individual data point.  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

fig = px.box(  
    df,  
    x='category',  
    y='units_in_stock',  
    color='category',  
    points='all',  
    title='Units in Stock by Category',  
    labels={'category': 'Category', 'units_in_stock': 'Units in Stock'},  
)  

fig.show()  
```  

## Heatmap — correlation between numeric columns  

A heatmap shows a matrix of numbers as colors. Correlation values are between  
`-1` and `1`, so we fix the color scale with `zmin=-1` and `zmax=1`.  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

# Correlations only work on numeric columns  
corr = df[['id', 'unit_price', 'units_in_stock']].corr()  

fig = px.imshow(  
    corr,  
    text_auto='.2f',  # print the number in each cell  
    color_continuous_scale='RdBu',  
    zmin=-1,  
    zmax=1,  
    title='Correlation Matrix of Product Columns',  
)  

fig.show()  
```  

## Small multiples with facets  

**Facets** repeat the same chart for each category in its own small panel.  
This is an easy way to compare groups without overlapping lines or dots.  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.read_csv('data/products.csv')  

fig = px.scatter(  
    df,  
    x='unit_price',  
    y='units_in_stock',  
    color='category',  
    facet_col='category',      # one panel per category  
    facet_col_wrap=4,          # 4 panels per row  
    hover_name='product_name',  
    title='Unit Price vs Units in Stock by Category',  
    labels={'unit_price': 'Unit Price ($)', 'units_in_stock': 'Units in Stock'},  
)  

fig.show()  
```  

For more layout control (for example, mixing a bar chart and a line chart in one  
figure), Plotly has `plotly.subplots.make_subplots`. The `facet_col` option in  
`px` covers most day-to-day needs.  

## Candlestick chart for BTC price  

A **candlestick chart** shows open, high, low, and close prices for a time  
period. Financial traders use it to see price movement and volatility. Here we  
use `plotly.graph_objects` because candlesticks are not part of  
`plotly.express`.  

The example downloads recent daily BTC/USDT candles from the public Binance API.  
You need an internet connection. Some regions block the Binance API; the error  
message below explains what to do if that happens.  

```python  
import pandas as pd  
import plotly.graph_objects as go  
import requests  

# Binance API endpoint and parameters  
url = 'https://api.binance.com/api/v3/klines'  
params = {  
    'symbol': 'BTCUSDT',  
    'interval': '1d',   # one candle per day  
    'limit': 30,        # last 30 candles  
}  

try:  
    response = requests.get(url, params=params, timeout=15)  
    response.raise_for_status()  # raise an error for HTTP error codes  
    data = response.json()  
except requests.RequestException as exc:  
    raise SystemExit(  
        f'Could not download data from Binance: {exc}\n'  
        'The API may be blocked in your region or unavailable right now.'  
    )  

# Binance returns rows as lists; give them readable column names  
df = pd.DataFrame(data, columns=[  
    'timestamp', 'open', 'high', 'low', 'close', 'volume', 'close_time',  
    'quote_asset_volume', 'number_of_trades', 'taker_buy_base_asset_volume',  
    'taker_buy_quote_asset_volume', 'ignore',  
])  

# Convert text numbers to real numbers  
for column in ['open', 'high', 'low', 'close']:  
    df[column] = pd.to_numeric(df[column])  

# Binance timestamps are in milliseconds since 1970  
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')  

fig = go.Figure(data=[go.Candlestick(  
    x=df['timestamp'],  
    open=df['open'],  
    high=df['high'],  
    low=df['low'],  
    close=df['close'],  
)])  

fig.update_layout(  
    title='Bitcoin (BTC) Candlestick Chart Over the Last 30 Days',  
    xaxis_title='Date',  
    yaxis_title='Price (USDT)',  
    xaxis_rangeslider_visible=False,  
)  

fig.show()  
```  

A green or red candle represents one day: the thick body spans open to close  
(green if close is higher than open, red if lower), and the thin lines show the  
day's high and low.  

## Saving and styling Plotly charts  

`fig.show()` is for looking at a chart now. To keep a chart, use one of these  
methods:  

```python  
import pandas as pd  
import plotly.express as px  

df = pd.DataFrame({  
    'Year': [2010, 2011, 2012, 2013, 2014],  
    'Sales': [100, 200, 300, 400, 500],  
})  

fig = px.line(df, x='Year', y='Sales', title='Sales Over Time')  

# Styling: layout settings for the whole figure  
fig.update_layout(  
    template='plotly_white',  
    xaxis_title='Year',  
    yaxis_title='Sales ($)',  
    hovermode='x unified',  # one tooltip showing all series at that x  
)  

# Styling: properties of the line itself  
fig.update_traces(mode='lines+markers', line_color='green', line_width=3)  

fig.show()  

# Save an interactive HTML file: works everywhere, no extra packages  
fig.write_html('plotly_sales.html')  

# Save a static image (PNG, SVG, PDF): needs Kaleido  
# pip install kaleido  
# fig.write_image('plotly_sales.png')  
```  

- `fig.write_html('file.html')` creates a standalone interactive page you can  
  open in any browser or share with colleagues.  
- `fig.write_image('file.png')` creates a static image and requires the  
  `kaleido` package. Newer versions of Kaleido may also need a Chrome/Chromium  
  browser installed.  
- `fig.update_layout(...)` changes the overall figure (titles, axes, legend,  
  template, size).  
- `fig.update_traces(...)` changes the data marks (line color, width, markers,  
  bar opacity, and so on).  
- Built-in templates include `'plotly'`, `'plotly_white'`, `'plotly_dark'`,  
  `'ggplot2'`, and `'seaborn'`.  

## Quick summary  

- Import `plotly.express as px` for quick charts, and  
  `plotly.graph_objects as go` for lower-level control (for example,  
  candlesticks).  
- Pass a DataFrame and column names: `px.line(df, x=..., y=...)`.  
- `fig.show()` displays interactively; `fig.write_html(...)` saves for later.  
- `fig.update_layout(...)` styles the figure, `fig.update_traces(...)` styles  
  the data marks.  
- Keep plotted numeric columns as floats; use `Decimal` only for calculations.  
- `px.histogram`, `px.box`, `px.imshow`, and `facet_col=` cover many common  
  visualizations with very little code.  
