# Charts  

Pandas can draw charts directly from a DataFrame or Series with `.plot(kind=...)`.  
Under the hood it uses Matplotlib, so the usual Matplotlib options work too.  

This page is a short overview of plotting from DataFrames. For the complete,  
beginner-friendly chart guides (line, bar, pie, scatter, histogram, heatmap,  
subplots, Plotly, finplot), see the [Charts guide](../charts/README.md). The  
[Pandas plotting article](../charts/pandas_plotting.md) has many more DataFrame  
examples.  

## Install Matplotlib  

```bash  
pip install matplotlib  
```  

## Bar chart: average unit price by category  

1. Group the data by category and calculate the mean price.  
2. Sort the result from highest to lowest.  
3. Plot the Series with `.plot(kind='bar')`.  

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
fig.savefig('pandas_chart_bar.png', bbox_inches='tight')  
plt.show()  
```  

When you plot a Series, its index (`category` names here) becomes the x-axis  
labels automatically, so we did not need `set_xticklabels`.  

## Line chart: monthly sales  

Store the months in the order you want on the x axis; `.plot(kind='line')`  
draws the rows in DataFrame order.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

sales = pd.DataFrame({  
    'month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],  
    'sales': [120, 135, 150, 142, 170, 190],  
})  

fig, ax = plt.subplots(figsize=(8, 4))  
sales.plot(  
    kind='line',  
    x='month',  
    y='sales',  
    marker='o',  
    ax=ax,  
    color='tab:blue',  
)  

ax.set_title('Monthly sales')  
ax.set_xlabel('Month')  
ax.set_ylabel('Sales ($)')  
ax.grid(True, alpha=0.3)  

fig.tight_layout()  
fig.savefig('pandas_chart_line.png', bbox_inches='tight')  
plt.show()  
```  

## Quick summary  

- Group and summarize first, then plot the result.  
- Use `series.plot(kind='bar')`, `df.plot(kind='line', x=..., y=...)`,  
  `kind='hist'`, `kind='scatter'`, `kind='pie'`, `kind='box'`.  
- Save with `fig.savefig('unique_name.png', bbox_inches='tight')`.  
- For more examples, continue with [Pandas plotting](../charts/pandas_plotting.md)  
  and the full [Charts guide](../charts/README.md).  
