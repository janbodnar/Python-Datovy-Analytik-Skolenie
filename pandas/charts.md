# Charts  

Pandas can draw charts straight from a Series or a DataFrame with the  
`.plot` method. Under the hood it uses Matplotlib, so you need Matplotlib  
installed, and all the usual Matplotlib options work too.  

This page is a short introduction. For complete chart guides (line, bar,  
pie, scatter, histogram, heatmap, subplots, Plotly, finplot), see the  
[Charts guide](../charts/README.md). The  
[Pandas plotting article](../charts/pandas_plotting.md) has many more  
DataFrame examples.  

## Install Matplotlib  

```bash  
pip install matplotlib  
```  

## Your first chart  

The simplest chart takes one line: call `.plot` on a Series, then  
`plt.show` to open the window.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

temps = pd.Series([3, 5, 9, 14, 18, 21])  

temps.plot()  
plt.show()  
```  

By default `.plot` draws a line chart. The index (0, 1, 2, ...) goes on  
the x axis and the values go on the y axis.  

## Line chart with labels  

A chart is easier to read when the x axis has meaningful labels and the  
chart has a title. Here we plot two columns of a DataFrame: `x` picks  
the column for the x axis, `y` the column for the y axis.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

sales = pd.DataFrame({  
    'month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],  
    'sales': [120, 135, 150, 142, 170, 190],  
})  

sales.plot(x='month', y='sales', marker='o',  
           title='Monthly sales', xlabel='Month', ylabel='Sales ($)')  
plt.show()  
```  

The rows are drawn in the order they appear in the DataFrame, so keep  
the months in the order you want them on the x axis. `marker='o'` adds a  
dot for each value.  

## Bar chart  

Use `kind='bar'` to draw bars instead of a line. Bars are a good choice  
for comparing separate categories.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

fruit = pd.DataFrame({  
    'fruit': ['apples', 'bananas', 'oranges', 'plums'],  
    'sold': [40, 25, 32, 12],  
})  

fruit.plot(kind='bar', x='fruit', y='sold', legend=False,  
           title='Fruit sold today', xlabel='Fruit', ylabel='Pieces')  
plt.show()  
```  

`legend=False` hides the legend; with a single column it adds nothing.  

## Other chart kinds  

Change the `kind` argument to get other charts:  

| kind        | chart                       | typical use                    |  
|-------------|-----------------------------|--------------------------------|  
| `'line'`    | line chart (the default)    | values over time               |  
| `'bar'`     | vertical bars               | comparing categories           |  
| `'barh'`    | horizontal bars             | long category names            |  
| `'hist'`    | histogram                   | how values are spread out      |  
| `'pie'`     | pie chart                   | parts of a whole               |  
| `'scatter'` | scatter plot (needs x, y)   | relation between two columns   |  
| `'box'`     | box plot                    | spread and outliers            |  

For example, a histogram of exam scores:  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

scores = pd.Series([55, 62, 68, 70, 71, 75, 78, 80, 82, 85, 88, 91, 95])  

scores.plot(kind='hist', bins=5, title='Exam scores')  
plt.show()  
```  

## Summarize first, then plot  

Real data usually needs to be summarized before it is plotted. In this  
example we read products from a CSV file and show the average unit price  
in each category.  

1. Group the rows by category and calculate the mean price.  
2. Sort the result from highest to lowest.  
3. Plot the resulting Series as a bar chart.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

avg_price = (  
    df.groupby('category')['unit_price']  
    .mean()  
    .sort_values(ascending=False)  
)  

avg_price.plot(kind='bar', title='Average unit price by category',  
               xlabel='Category', ylabel='Average unit price ($)')  
plt.show()  
```  

`groupby` returns a Series whose index holds the category names. When  
you plot a Series, its index becomes the x axis labels automatically.  

## More control: figure, axes, and saving  

For more control, create the figure and axes yourself with  
`plt.subplots` and pass the axes to `.plot` with `ax=ax`. Then you can  
set the chart size, add a grid, and save the chart to a file.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

avg_price = (  
    df.groupby('category')['unit_price']  
    .mean()  
    .sort_values(ascending=False)  
)  

fig, ax = plt.subplots(figsize=(8, 4))  
avg_price.plot(kind='bar', ax=ax, color='tab:blue')  

ax.set_title('Average unit price by category')  
ax.set_xlabel('Category')  
ax.set_ylabel('Average unit price ($)')  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('avg_price.png')  
plt.show()  
```  

- `figsize=(8, 4)` sets the width and height in inches.  
- `ax.grid(axis='y', alpha=0.3)` adds light horizontal lines.  
- `fig.tight_layout()` keeps the labels from being cut off.  
- `fig.savefig` writes the chart to a PNG file. Call it before  
  `plt.show`, because the figure is cleared once the window is closed.  

## Quick summary  

- `series.plot()` draws a line chart; add `plt.show()` to display it.  
- Use `df.plot(x=..., y=...)` to choose the columns for a DataFrame.  
- Change the chart type with `kind=`: `'bar'`, `'hist'`, `'pie'`,  
  `'scatter'`, `'box'`, and more.  
- Add `title=`, `xlabel=`, and `ylabel=` to label the chart.  
- Summarize the data first (for example with `groupby`), then plot the result.  
- Use `fig, ax = plt.subplots()` for more control and `fig.savefig()` to save.  
- For more examples, continue with [Pandas plotting](../charts/pandas_plotting.md)  
  and the full [Charts guide](../charts/README.md).
