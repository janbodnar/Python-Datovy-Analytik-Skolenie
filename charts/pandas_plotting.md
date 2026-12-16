# Quick charts with Pandas  

You already know how to load data into a Pandas DataFrame. Good news: Pandas  
can also draw charts directly with `df.plot(...)`. Under the hood it uses  
Matplotlib, so you still get all the usual options for titles, labels, saving,  
and so on.  

This is the fastest way to explore a dataset: one line to group the data, one  
line to plot it.  

We use two files from the `data/` folder:  

- `data/products.csv` — columns: `id`, `product_name`, `category`,  
  `unit_price`, `units_in_stock`  
- `data/titanic.csv` — columns including `Age`, `Fare`, `Pclass`, `Survived`  

Run the examples from the project root so the `data/...` paths work.  

## Load the data first  

Before plotting, it is always a good idea to peek at the table. `head()` shows  
the first five rows.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
print(df.head())  
```  

## Bar chart: average unit price by category  

Here is a typical workflow:  

1. Group the rows by category.  
2. Take the mean of `unit_price` in each group.  
3. Sort from highest to lowest.  
4. Plot the result as a bar chart.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Group -> mean -> sort -> Series with category names as index  
avg_price = df.groupby('category')['unit_price'].mean().sort_values(ascending=False)  

fig, ax = plt.subplots(figsize=(8, 4))  
avg_price.plot(kind='bar', ax=ax, color='tab:blue')  

ax.set_title('Average unit price by category')  
ax.set_xlabel('Category')  
ax.set_ylabel('Average unit price ($)')  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('pandas_bar.png', bbox_inches='tight')  
plt.show()  
```  

When you plot a Pandas Series, the index (`category` names here) becomes the x  
axis labels automatically. That is why we did not need `set_xticklabels`.  

## Horizontal bar chart: top 10 products by units in stock  

Sorting values before plotting makes ranking charts much easier to read. We take  
the 10 products with the most units in stock and plot them horizontally.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Largest 10, then sort ascending so the largest bar appears at the top  
top10 = df.nlargest(10, 'units_in_stock').sort_values('units_in_stock')  

fig, ax = plt.subplots(figsize=(8, 5))  
top10.plot(  
    kind='barh',  
    x='product_name',  
    y='units_in_stock',  
    ax=ax,  
    color='tab:green',  
    legend=False,  
)  

ax.set_title('Top 10 products by units in stock')  
ax.set_xlabel('Units in stock')  
ax.set_ylabel('Product')  
ax.grid(axis='x', alpha=0.3)  

fig.tight_layout()  
fig.savefig('pandas_barh.png', bbox_inches='tight')  
plt.show()  
```  

With `kind='barh'` (horizontal bar), Pandas reads `x='product_name'` as the  
category labels (on the y axis) and `y='units_in_stock'` as the bar lengths.  
The parameter names stay `x` and `y` even though the chart is horizontal.  

## Pie / donut chart: share of stock by category  

`kind='pie'` draws a pie chart. We can turn it into a donut with  
`wedgeprops={'width': 0.4}`.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

stock_by_category = df.groupby('category')['units_in_stock'].sum()  

fig, ax = plt.subplots(figsize=(7, 7))  
stock_by_category.plot(  
    kind='pie',  
    ax=ax,  
    autopct='%1.1f%%',  
    startangle=90,  
    pctdistance=0.8,  
    wedgeprops={'width': 0.4, 'edgecolor': 'white'},  
)  

ax.set_title('Share of units in stock by category')  
ax.set_ylabel('')  # remove the automatic y-axis label next to the pie  
ax.axis('equal')  

fig.tight_layout()  
fig.savefig('pandas_pie.png', bbox_inches='tight')  
plt.show()  
```  

Pandas sets the y-axis label to the Series name by default, which looks odd  
next to a pie chart. `ax.set_ylabel('')` removes it.  

## Histogram: age distribution on the Titanic  

For continuous values, `kind='hist'` works like Matplotlib's `hist`. We use  
`.dropna()` to skip passengers whose age is missing.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

titanic = pd.read_csv('data/titanic.csv')  
ages = titanic['Age'].dropna()  

fig, ax = plt.subplots(figsize=(8, 4))  
ages.plot(kind='hist', bins=20, ax=ax, color='tab:orange', edgecolor='white')  

ax.set_title('Age distribution of Titanic passengers')  
ax.set_xlabel('Age (years)')  
ax.set_ylabel('Number of passengers')  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('pandas_hist.png', bbox_inches='tight')  
plt.show()  
```  

## Scatter chart: age vs fare  

`kind='scatter'` needs the column names for `x` and `y`.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

titanic = pd.read_csv('data/titanic.csv')  

fig, ax = plt.subplots(figsize=(8, 4))  
titanic.plot(  
    kind='scatter',  
    x='Age',  
    y='Fare',  
    ax=ax,  
    alpha=0.5,  
    color='tab:blue',  
    edgecolor='none',  
)  

ax.set_title('Age vs fare on the Titanic')  
ax.set_xlabel('Age (years)')  
ax.set_ylabel('Fare ($)')  
ax.grid(True, alpha=0.3)  

fig.tight_layout()  
fig.savefig('pandas_scatter.png', bbox_inches='tight')  
plt.show()  
```  

Most passengers paid low fares, and a few paid much more. Scatter charts make  
this kind of pattern easy to spot.  

## Line chart: monthly sales  

A line chart works the same way. Make sure the month order is the order you want  
on the x axis; Pandas plots rows in the order they appear in the DataFrame.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

sales = pd.DataFrame({  
    'month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],  
    'sales': [120, 135, 150, 142, 170, 190],  
})  

fig, ax = plt.subplots(figsize=(8, 4))  
sales.plot(kind='line', x='month', y='sales', marker='o', ax=ax, color='tab:blue')  

ax.set_title('Monthly sales')  
ax.set_xlabel('Month')  
ax.set_ylabel('Sales ($)')  
ax.grid(True, alpha=0.3)  

fig.tight_layout()  
fig.savefig('pandas_line.png', bbox_inches='tight')  
plt.show()  
```  

## Box plot: age by passenger class  

Pandas also wraps Matplotlib's box plot. `titanic.boxplot(...)` groups the data  
and draws one box per group in a single call.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

titanic = pd.read_csv('data/titanic.csv')  

fig, ax = plt.subplots(figsize=(8, 4))  
titanic.boxplot(column='Age', by='Pclass', ax=ax, grid=False)  

# Pandas adds its own figure title; clear it so only our title is shown  
fig.suptitle('')  
ax.set_title('Passenger age by class')  
ax.set_xlabel('Passenger class')  
ax.set_ylabel('Age (years)')  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('pandas_boxplot.png', bbox_inches='tight')  
plt.show()  
```  

## Quick summary  

- `df.plot(kind='line' | 'bar' | 'barh' | 'pie' | 'hist' | 'scatter' | 'box')`  
  draws common charts quickly.  
- Group with `groupby(...).mean()` or `.sum()` before plotting when you need  
  summaries.  
- Sort values first for ranking charts (bars).  
- Use `.dropna()` before plotting columns that contain missing values.  
- For full control (unusual layouts, annotations, combined charts), use  
  Matplotlib or Plotly as shown in the other files.  
