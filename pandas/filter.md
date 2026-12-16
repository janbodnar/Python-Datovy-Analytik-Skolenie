# Filter operations  

**Filtering** means keeping only the rows that match a condition, for example  
"all products with a price greater than 40" or "all employees in the Finance  
team". Filtering is one of the most common tasks in data analysis.  

In this article we learn:  

- how boolean masks work,  
- combine conditions with `&` (AND) and `|` (OR),  
- use `isin`, `~` (NOT), `str.contains`, and `query`,  
- filter numbers with `between`,  
- filter missing values,  
- use `apply` for custom conditions,  
- the difference between `.filter()` (filters labels) and filtering rows by  
  values.  

## How boolean masks work  

A comparison like `df['unit_price'] > 40` is applied to every row and produces a  
Series of `True` and `False` values — this is called a **boolean mask**. When we  
put that mask inside `df[...]`, Pandas keeps only the rows where the mask is  
`True`.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# A boolean mask: True where unit_price > 40, False elsewhere  
mask = df['unit_price'] > 40  
print(mask.head(10))  

# Keep the rows where the mask is True  
filtered_df = df[mask]  
print(len(filtered_df))  
print(filtered_df.head().to_string(index=False))  
```  

You can write both steps in one line: `df[df['unit_price'] > 40]`. They mean  
exactly the same thing.  

### Show products with empty stock  

This example from the original README finds products where `units_in_stock` is  
exactly zero.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

df_empty_stocks = df[df['units_in_stock'] == 0]  
print(len(df_empty_stocks))  
print(df_empty_stocks.head().to_string(index=False))  
```  

> **Important:** Use `==` for comparison, not `=`. A single `=` assigns a value;  
> a double `==` asks "is it equal?".  

## Filter rows by multiple conditions  

Combine two conditions with `&` for AND (both must be true) or `|` for OR (at  
least one must be true). **Always wrap each condition in parentheses**, because  
`&` and `|` have higher precedence than comparisons like `>`.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# unit_price > 20 AND units_in_stock < 50  
filtered_df = df[(df['unit_price'] > 20) & (df['units_in_stock'] < 50)]  

print(len(filtered_df))  
print(filtered_df.head(10).to_string(index=False))  
```  

Compare with the wrong version (no parentheses):  
`df['unit_price'] > 20 & df['units_in_stock'] < 50` raises an error because  
Pandas tries to evaluate `20 & df['units_in_stock']` first.  

Also use `&` and `|`, not Python's keywords `and` and `or`, when working with  
Series. `and`/`or` expect a single `True`/`False`, not a whole column.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# OR: category is Seafood OR Beverages  
filtered_df = df[(df['category'] == 'Seafood') | (df['category'] == 'Beverages')]  

print(len(filtered_df))  
print(filtered_df.head(10).to_string(index=False))  
```  

## Filter rows with `isin`  

`isin([...])` checks whether each value is in a list of allowed values. It is  
much cleaner than chaining many `|` conditions.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Keep rows where category is either Beverages or Condiments  
filtered_df = df[df['category'].isin(['Beverages', 'Condiments'])]  
print(filtered_df.head(10).to_string(index=False))  
```  

## Filter rows by negation with `~`  

The `~` operator means NOT. It flips `True` to `False` and `False` to `True`.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Keep rows where category is NOT Condiments  
filtered_df = df[~df['category'].isin(['Condiments'])]  
print(len(filtered_df))  
print(filtered_df.head(10).to_string(index=False))  
```  

You can also negate a single comparison: `df[~(df['unit_price'] > 40)]` is the  
same as `df[df['unit_price'] <= 40]`.  

## Filter rows by string matching  

For text columns, `.str` gives access to string methods. `str.contains('text')`  
keeps rows where the text contains the given substring.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Product name contains "Che" (uppercase C, lowercase he)  
filtered_df = df[df['product_name'].str.contains('Che')]  
print(filtered_df)  

print('---------------------------------')  

# Case-insensitive search: both "Che..." and "che..." match  
filtered_df = df[df['product_name'].str.contains('che', case=False)]  
print(filtered_df)  
```  

By default `str.contains` is case-sensitive. Options you will often use:  

- `case=False` — ignore uppercase/lowercase differences,  
- `na=False` — treat missing values as `False` instead of raising an error or  
  returning `NaN`.  

## Filter rows based on index labels  

The DataFrame index starts at 0 by default. `.loc[[...]]` selects rows by their  
**labels** (not positions). Here we keep the rows with labels 0, 1, 5, 6, and 7.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

filtered_df = df.loc[[0, 1, 5, 6, 7]]  
print(filtered_df.to_string(index=False))  
```  

> **Tip:** If you changed the index (for example set it to product ids), these  
> numbers refer to the new labels, not to row positions. Use `.iloc` when you  
> want positions.  

## Filter rows with `query`  

`query()` lets you write the condition as a readable string. It is convenient  
when there are several conditions.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Use "and" / "or" inside a query string (no & / | needed)  
filtered_df = df.query("unit_price > 20 and category == 'Seafood'")  
print(filtered_df.to_string(index=False))  
```  

Notes:  

- Inside the query string, text values need quotes: `category == 'Seafood'`.  
- Use `and`, `or`, and `not` inside `query`; do not use `&`, `|`, `~`.  
- For dynamic values from Python variables, prefix the variable with `@`  
  (for example `"unit_price > @min_price"`).  

## Filter numbers with `between`  

`Series.between(low, high)` returns `True` for values inside a range. Both ends  
are included by default.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

# Products with price from 10 to 20 inclusive  
filtered_df = df[df['unit_price'].between(10, 20)]  
print(len(filtered_df))  
print(filtered_df.head(10).to_string(index=False))  
```  

## Filter rows using a function with `apply`  

Sometimes the condition is more complex than a simple comparison. You can write  
a normal Python function and use `.apply()` to call it for each value of a  
column. The function must return `True` or `False`.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  


def price_filter(price):  
    return price > 40  


# apply(price_filter) returns a boolean mask  
filtered_df = df[df['unit_price'].apply(price_filter)]  
print(len(filtered_df))  
print(filtered_df.head().to_string(index=False))  
```  

> **Performance tip:** `apply` is handy for custom logic, but it is slower than  
> vectorized conditions like `df['unit_price'] > 40`. Use direct comparisons  
> when you can.  

## Filter missing values  

Missing values are represented by `NaN`. `isna()` (or `isnull()`) returns `True`  
for missing values, and `notna()` (or `notnull()`) returns `True` for values  
that are present.  

```python  
import pandas as pd  

df = pd.read_csv('data/people_missing.csv')  

print(df)  

# Rows where Age is missing  
print('\nMissing Age:')  
print(df[df['Age'].isna()])  

# Rows where Age is present  
print('\nAge is present:')  
print(df[df['Age'].notna()])  

# Combine: City is missing AND Age is present  
print('\nMissing City, present Age:')  
print(df[df['City'].isna() & df['Age'].notna()])  
```  

There is also `df.dropna()`, which removes rows with missing values, and  
`df.fillna(...)`, which replaces them. Both are explained in  
[Cleaning data](cleaning.md).  

## The `filter()` function (filters labels, not values)  

Pandas has a method called `filter()`. Be careful: it filters **rows or columns  
by labels**, not by cell values. To filter values, use boolean masks as above.  

### Filter rows by named index labels  

```python  
import pandas as pd  

data = {  
    'product_name': ['Chai', 'Chang', 'Aniseed Syrup', "Chef Anton's Cajun Seasoning", "Chef Anton's Gumbo Mix"],  
    'category': ['Beverages', 'Beverages', 'Condiments', 'Condiments', 'Condiments'],  
    'unit_price': [18.0, 19.0, 10.0, 22.0, 21.35],  
    'units_in_stock': [39, 17, 13, 53, 0],  
}  
df = pd.DataFrame(data)  
df.index = ['P001', 'P002', 'P003', 'P004', 'P005']  

# Keep only these index labels (axis=0 means rows)  
filtered_df = df.filter(items=['P001', 'P003', 'P005'], axis=0)  
print(filtered_df)  
```  

### Filter columns by name  

```python  
import pandas as pd  

data = {  
    'product_name': ['Chai', 'Chang', 'Aniseed Syrup', "Chef Anton's Cajun Seasoning", "Chef Anton's Gumbo Mix"],  
    'category': ['Beverages', 'Beverages', 'Condiments', 'Condiments', 'Condiments'],  
    'unit_price': [18.0, 19.0, 10.0, 22.0, 21.35],  
    'units_in_stock': [39, 17, 13, 53, 0],  
}  
df = pd.DataFrame(data)  

# Keep only these columns (axis=1 means columns)  
filtered_df = df.filter(items=['product_name', 'unit_price'], axis=1)  
print(filtered_df)  
```  

`filter()` also accepts `like='price'` (substring match) and `regex='...'`  
(regular expression). It is useful when column names follow a pattern, but it  
does not look at the data inside the cells.  

## Quick reference  

| Method / expression | What it does | Example |  
|---|---|---|  
| `df[mask]` | Keep rows where a boolean mask is `True` | `df[df['unit_price'] > 25]` |  
| `df.loc[mask]` | Same, using label-based `.loc` | `df.loc[df['unit_price'] > 25]` |  
| `df.iloc[a:b]` | Select rows by integer position | `df.iloc[0:5]` |  
| `&`, `\|`, `~` | Combine / negate boolean masks | `df[(df['a'] > 1) & (df['b'] < 5)]` |  
| `Series.isin(list)` | Value is one of the listed values | `df[df['category'].isin(['A', 'B'])]` |  
| `Series.between(a, b)` | Value is between two numbers (inclusive) | `df[df['unit_price'].between(10, 20)]` |  
| `Series.str.contains('x')` | Text contains a substring | `df[df['name'].str.contains('Che', case=False)]` |  
| `Series.isna()` / `notna()` | Missing / not missing | `df[df['Age'].notna()]` |  
| `df.query('...')` | Filter with a readable expression string | `df.query("unit_price > 25")` |  
| `Series.apply(func)` | Apply a custom function | `df[df['unit_price'].apply(func)]` |  
| `df.dropna()` | Remove rows with missing values | `df.dropna()` |  
| `df.filter(items=[...], axis=...)` | Filter rows/columns by labels | `df.filter(items=['unit_price'], axis=1)` |  
| `df.groupby('col').filter(func)` | Keep/drop whole groups | `grouped.filter(lambda g: len(g) > 10)` |  

## Quick summary  

- A condition like `df['unit_price'] > 40` creates a boolean mask; put it inside  
  `df[...]` to keep matching rows.  
- Wrap each condition in parentheses when using `&` or `|`.  
- Use `isin` for membership tests and `~` to negate.  
- Use `.str.contains(..., case=False)` for text search.  
- `query()` gives a clean shorthand for readable conditions.  
- `filter()` filters labels (row/column names), not values.  
- Prefer vectorized conditions over `.apply()` when possible.  
