# Groups  

Grouping is one of the most useful operations in Pandas. It lets us split data  
into groups, calculate something for each group, and combine the results.  

Think of a shop with 77 products in 8 categories. Instead of calculating the  
average price of all products, we can ask: "What is the average price in each  
category?" This is called **split-apply-combine**:  

1. **Split** the rows into groups (for example, by `category`).  
2. **Apply** a calculation to each group (for example, `mean()` or `sum()`).  
3. **Combine** the results into a new Series or DataFrame.  

In this article we use `data/products.csv`.  

## Counting groups  

Before aggregating, it helps to see how many groups and rows there are.  
`nunique()` counts unique values in a column, `ngroups` tells how many groups a  
`groupby` object has, and `size()` counts the rows in each group.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

print(df['category'].nunique())  # number of different categories  

g = df.groupby('category')  
print(g.ngroups)                 # number of groups  
print(g.size())                  # number of rows in each group  
```  

`df.groupby('category')` does not calculate anything yet; it creates a  
**groupby object** that knows how to split the rows. A calculation such as  
`.size()`, `.mean()`, or `.sum()` turns it into a result.  

## Group by and calculate the mean  

Select the numeric columns we want to calculate, then call `.mean()`. The  
category names become the index of the result.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Select only numeric columns for the mean calculation  
numeric_columns = ['unit_price', 'units_in_stock']  
grouped = df.groupby('category')[numeric_columns].mean()  

print(grouped)  
```  

Now each row in `grouped` represents one category. We can see, for example,  
which category has the highest average product price and average stock.  

## Aggregates with multiple functions  

The `agg()` method lets us calculate several statistics at once. Pass a  
dictionary where each key is a column and each value is a function name or a  
list of function names.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

grouped = df.groupby('category').agg({  
    'unit_price': ['mean', 'min', 'max'],  
    'units_in_stock': 'sum',  
})  
print(grouped)  
```  

The result has a two-level column header: first the column name, then the  
function name. For example, `('unit_price', 'mean')` is the average price in  
that category, and `('units_in_stock', 'sum')` is the total stock.  

Useful built-in aggregation functions include `mean`, `sum`, `count`, `min`,  
`max`, `median`, `std`, and `var`.  

## Group by multiple columns  

You can group by more than one column by passing a list. Each combination of  
values becomes its own group.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Each product belongs to one category, so group keys are (category, product_name)  
grouped = df.groupby(['category', 'product_name'])['units_in_stock'].sum()  

print(grouped.head(10))  
```  

With two grouping columns, the result has a **MultiIndex** with two levels:  
category and product name. The output is still easy to read, and `.head(10)`  
shows the first ten combinations.  

## First, last, and nth rows in each group  

Groupby objects have convenience methods to pick rows from each group:  

- `first()` — first non-missing row in each group,  
- `last()` — last non-missing row in each group,  
- `nth(n)` — the row at position `n` (starting from 0) in each group.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
g = df.groupby('category')  

print('First product in each category:')  
print(g.first()[['product_name', 'unit_price']])  

print('Last product in each category:')  
print(g.last()[['product_name', 'unit_price']])  

# Position 6 means the 7th row of each group; categories with fewer rows are skipped  
print('Row at position 6 in each category:')  
print(g.nth(6)[['product_name', 'unit_price']])  
```  

> **Note:** `nth(6)` starts counting at 0, so it picks the 7th row of each  
> group. Categories with fewer than 7 products do not appear in the result.  

## Iterate over groups  

A groupby object can be looped over. Each iteration gives a `(group_name,  
group_dataframe)` pair. `group_dataframe` is a normal DataFrame containing only  
the rows of that group.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

for category, group in df.groupby('category'):  
    print(f'Category: {category} ({len(group)} products)')  
    print(group.head(2)[['product_name', 'unit_price']])  
    print('--------------------------------')  
```  

This is handy for custom reports, but most everyday calculations can be done  
faster with `.agg()`, `.mean()`, `.sum()`, and similar methods.  

## Retrieving a specific group  

`get_group('name')` returns one group as a DataFrame. It gives the same rows as  
filtering with `df[df['category'] == 'name']`.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
g = df.groupby('category')  

seafood = g.get_group('Seafood')  
print(seafood.to_string(index=False))  

print(80 * '-')  

produce_by_mask = df[df['category'] == 'Produce']  
print(produce_by_mask.to_string(index=False))  
```  

Use `get_group` when you already have a groupby object and know the group name.  
Use a boolean filter when you want to keep the code simple.  

## The `describe` function per group  

`describe()` also works on grouped data. It gives count, mean, standard  
deviation, min, quartiles, and max for each category and numeric column.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
g = df.groupby('category')  

print(g[['unit_price', 'units_in_stock']].describe())  
```  

This creates a large table: for each category you get eight statistic rows. It  
is a quick way to compare distributions between groups.  

## Aggregations with Pandas and NumPy  

Instead of writing many separate `print()` blocks, we can pass a list of  
aggregations to `.agg()`. This works for a single group or for every group at  
once.  

```python  
import numpy as np  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
g = df.groupby('category')  

# Look at one group, Beverages  
beverages = g.get_group('Beverages')[['unit_price', 'units_in_stock']]  

# Several built-in aggregations in one call  
print(beverages.agg(['mean', 'median', 'std', 'min', 'max', 'sum']))  


# A custom function: price range (max - min)  
def price_range(values):  
    return values.max() - values.min()  


print('\nPrice range by category:')  
print(g['unit_price'].agg(price_range))  

# NumPy functions also work inside agg (here the 25th percentile)  
print('\n25th percentile of unit_price by category:')  
print(g['unit_price'].agg(lambda values: np.percentile(values, 25)))  
```  

What each statistic means:  

- **mean**: average value  
- **median**: middle value when sorted  
- **std**: standard deviation (how spread out the values are)  
- **min / max**: smallest and largest value  
- **sum**: total  
- **custom function**: any function that takes a Series and returns one number  

> **Tip:** Prefer native Pandas methods like `.mean()` and `.agg(['mean',  
> 'std'])` over wrapping NumPy functions in `.agg(np.mean)`. They are clearer  
> and less likely to change behavior between Pandas versions.  

## Filter groups by group size  

`groupby(...).filter(function)` keeps or removes **whole groups**. The function  
receives each group as a DataFrame and must return `True` (keep the group) or  
`False` (drop it).  

Here we keep only categories with more than 11 products. The result is still a  
DataFrame containing the rows from the qualifying groups.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
grouped = df.groupby('category')  

# Keep groups (categories) that have more than 11 products  
filtered_groups = grouped.filter(lambda group: len(group) > 11)  

# Check which groups remained  
print(filtered_groups.groupby('category').size())  
print(filtered_groups[['product_name', 'category']].head(10).to_string(index=False))  
```  

Notice the difference:  

- `.filter(...)` returns rows from the original DataFrame (whole groups kept or  
  dropped).  
- `.agg(...)` returns one summary value per group.  

## Filter groups by a group calculation  

The filter function can also look at calculations. Here we keep categories where  
the sum of `unit_price` is greater than 300.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
grouped = df.groupby('category')  

# Keep only categories where the sum of unit_price is above 300  
large_categories = grouped.filter(lambda group: group['unit_price'].sum() > 300)  

summary = large_categories.groupby('category')[['unit_price', 'units_in_stock']].sum()  
summary.columns = ['Sum of unit_price', 'Sum of units_in_stock']  
print('Categories with unit_price sum > 300:')  
print(summary)  

print('---------------------------------')  

# The complementary filter: categories where the sum is 300 or less  
small_categories = grouped.filter(lambda group: group['unit_price'].sum() <= 300)  
summary_small = small_categories.groupby('category')[['unit_price', 'units_in_stock']].sum()  
summary_small.columns = ['Sum of unit_price', 'Sum of units_in_stock']  
print('Categories with unit_price sum <= 300:')  
print(summary_small)  
```  

The same groupby object `grouped` can be reused for several filters because  
`.filter()` does not consume or change it.  

## Apply a custom function  

For a single number per group, `.agg()` on one column is usually the clearest  
choice. Pandas also has `.apply()`, which passes each whole group DataFrame to a  
function. Here both give the price range per category.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  


# For agg on one column, the function receives the unit_price Series  
def price_range_series(values):  
    return values.max() - values.min()  


# For apply on the whole DataFrame, the function receives the group DataFrame  
def price_range_group(group):  
    return group['unit_price'].max() - group['unit_price'].min()  


# Using agg on one column  
range_by_agg = df.groupby('category')['unit_price'].agg(price_range_series)  
print('Using agg():')  
print(range_by_agg)  

print('---------------------------------')  

# Using apply on the whole DataFrame  
range_by_apply = df.groupby('category').apply(price_range_group)  
print('Using apply():')  
print(range_by_apply)  
```  

Both results show the difference between the highest and lowest unit price in  
each category. In new code, `.agg()` on the needed column is preferred because it  
is simpler and faster; `.apply()` is useful when a function needs several  
columns of the group.  

## Quick summary  

- `df.groupby('category')` splits rows into groups.  
- `.size()`, `.mean()`, `.sum()`, `.agg(...)`, and `.describe()` calculate per  
  group and combine results.  
- `.agg({'col': ['mean', 'max']})` runs multiple aggregations at once.  
- `.groupby([...])` creates groups from several columns (MultiIndex result).  
- `g.first()`, `g.last()`, and `g.nth(n)` pick rows from each group.  
- Loop over groups with `for name, group in grouped:`.  
- `g.get_group('name')` gets one group as a DataFrame.  
- `grouped.filter(...)` keeps or drops whole groups based on a condition.  
- Prefer `.agg()` for one value per group; use `.apply()` when you need the  
  whole group DataFrame.  
