# Sorting  

Sorting means arranging rows in a chosen order: for example from the cheapest  
product to the most expensive one, or alphabetically by category.  

Pandas has two main sorting methods:  

- `sort_values()` sorts rows by the values in one or more columns.  
- `sort_index()` sorts rows by their index labels.  

Both methods return a new DataFrame by default, so the original DataFrame stays  
unchanged unless you assign the result back.  

## Sort by a single column  

The `by` parameter names the column to sort by. By default the order is  
ascending (smallest value first).  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Cheapest products first  
sorted_df = df.sort_values(by='unit_price')  

print(sorted_df[['product_name', 'unit_price']].head(10).to_string(index=False))  
```  

Hints:  

- `sort_values(by='unit_price')` sorts from small to large.  
- `.head(10)` shows the first 10 sorted rows. The sorted rows are still in the  
  DataFrame, we are just printing the top 10.  
- The original DataFrame is not changed; `sorted_df` is a new DataFrame.  

## Sort in descending order  

Set `ascending=False` to sort from largest to smallest.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Most expensive products first  
sorted_df = df.sort_values(by='unit_price', ascending=False)  

print(sorted_df[['product_name', 'unit_price']].head(10).to_string(index=False))  
```  

## Sort by multiple columns  

Pass a list of column names to `by`. Pandas sorts by the first column, and when  
two rows have the same value in the first column, it uses the next column as a  
tie-breaker.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# First by category (A-Z), then by unit_price (cheapest first within each category)  
sorted_df = df.sort_values(by=['category', 'unit_price'])  

print(sorted_df[['product_name', 'category', 'unit_price']].head(15).to_string(index=False))  
```  

### Different direction for each column  

When sorting by several columns, `ascending` can be a list of the same length as  
`by`. Each `True` means ascending and each `False` means descending for the  
matching column.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# category A-Z, then unit_price highest first, then units_in_stock lowest first  
sorted_df = df.sort_values(  
    by=['category', 'unit_price', 'units_in_stock'],  
    ascending=[True, False, True],  
)  

print(  
    sorted_df[['product_name', 'category', 'unit_price', 'units_in_stock']]  
    .head(15)  
    .to_string(index=False)  
)  
```  

## Sort by index  

`sort_index()` sorts by the index labels instead of column values. This is  
useful when the index is meaningful (for example, a product ID) and the rows got  
out of order after filtering or concatenating.  

```python  
import pandas as pd  

# Use product id as the DataFrame index  
df = pd.read_csv('data/products.csv', index_col='id')  

# Sort by index in descending order  
sorted_df = df.sort_index(ascending=False)  

print(sorted_df[['product_name', 'unit_price']].head(10))  
```  

If the index is already sorted in ascending order, `sort_index()` keeps the  
order; passing `ascending=False` reverses it.  

## Custom sort order  

Sometimes alphabetical order is not what we want. For categories, we may want a  
specific business order, for example the most important category first. We can  
turn the column into an **ordered categorical** type with  
`pd.Categorical(..., categories=..., ordered=True)`.  

> **Important:** List **all** categories that exist in the column. Any value not  
> in `categories` becomes missing (`NaN`) and is no longer sorted as a category.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# All 8 categories in the order we want  
category_order = [  
    'Condiments',  
    'Beverages',  
    'Produce',  
    'Meat/Poultry',  
    'Seafood',  
    'Dairy Products',  
    'Confections',  
    'Grains/Cereals',  
]  

df['category'] = pd.Categorical(  
    df['category'],  
    categories=category_order,  
    ordered=True,  
)  

# Sort using the custom category order  
sorted_df = df.sort_values(by='category')  

print(sorted_df[['product_name', 'category']].head(15).to_string(index=False))  
```  

The rows now follow the order in `category_order`: Condiments first, then  
Beverages, and so on.  

## Missing values while sorting  

By default, missing values (`NaN`) are placed at the end when sorting. Use  
`na_position='first'` to put them at the beginning.  

```python  
import pandas as pd  

df = pd.read_csv('data/people_missing.csv')  

print('Missing ages last (default):')  
print(df.sort_values(by='Age', na_position='last'))  

print('\nMissing ages first:')  
print(df.sort_values(by='Age', na_position='first'))  
```  

## Quick summary  

- `df.sort_values(by='column')` sorts ascending by default.  
- Add `ascending=False` for descending order.  
- Pass a list to `by=[...]` to sort by several columns; pass a matching list to  
  `ascending=[True, False, ...]` for different directions.  
- `df.sort_index()` sorts by row labels.  
- Use `pd.Categorical(..., categories=..., ordered=True)` for a custom category  
  order; include every category.  
- Use `na_position='first'` or `'last'` to control where missing values go.  
