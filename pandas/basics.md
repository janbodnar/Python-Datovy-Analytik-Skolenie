# Basics  

In this article we learn the everyday basics of working with Pandas:  

- how to create a DataFrame,  
- how to load data from a CSV file,  
- how to inspect the data,  
- how to add, rename, and remove columns,  
- how to work with the index,  
- basic statistics and the `axis` parameter,  
- how to convert a DataFrame to a dictionary and export it to a CSV file.  

If you have not installed Pandas yet, see [README.md](README.md).  

## Create a DataFrame  

A `DataFrame` is a table. We can create one from a list of rows and give the  
columns names with the `columns` argument.  

```python  
import pandas as pd  

data = [['Alex', 10], ['Ronald', 18], ['Jane', 33]]  
df = pd.DataFrame(data, columns=['Name', 'Age'])  

print(df)  
print(df.columns)   # column names  
print(df.index)     # row labels  
print(df.values)    # data as a NumPy array  
print(df.shape)     # (3, 2) -> 3 rows, 2 columns  
print(df.size)      # 6 values in total  
```  

What we see:  

- `df.columns` gives the column names: `Index(['Name', 'Age'], dtype='str')`.  
- `df.index` gives the row labels: by default `RangeIndex(start=0, stop=3, step=1)`.  
- `df.shape` is a pair `(rows, columns)`, and `df.size` is `rows * columns`.  
- `df.values` is useful when you need the raw NumPy array, but most of the time  
  we work directly with the DataFrame.  

## Load a CSV file  

Real data usually lives in a file. `pd.read_csv` reads a CSV file and returns a  
DataFrame. The `products.csv` file has 77 products.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

print(df.head())   # first 5 rows  
print(df.shape)    # (77, 5)  
```  

`head()` shows the first five rows by default. Use `head(10)` to see more rows.  
Later we will use `head()` in almost every example, because it is a quick way to  
check that the data loaded correctly.  

## Basic information  

`df.info()` gives a compact summary of the DataFrame: the number of rows, the  
column names, the data types, and how many values are missing (non-null).  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  
print(df.info())  
```  

The output tells us:  

- `RangeIndex: 77 entries` — there are 77 rows.  
- `product_name`, `category` are text columns (`str` in Pandas 3; older versions  
  show `object`).  
- `unit_price` is `float64` (numbers with decimals).  
- `units_in_stock` is `int64` (whole numbers).  

## The `describe` function  

`describe()` calculates basic statistics for numeric columns: count, mean,  
standard deviation, minimum, quartiles, and maximum.  

```python  
import pandas as pd  

s1 = pd.Series([1, 2, 3, 4, 5, 6, 7, 8])  
s2 = pd.Series([12, 23, 31, 14, 11, 61, 17, 18])  

data = {'Vals 1': s1, 'Vals 2': s2}  
df = pd.DataFrame(data)  

print(df.describe())  
```  

`describe()` excludes missing values (`NaN`) automatically. To describe a single  
column, select it first. The `mock_data.csv` file has a numeric `entries` column  
with some missing values, so the count is smaller than the total number of rows.  

```python  
import pandas as pd  

df = pd.read_csv('data/mock_data.csv')  

summary_entries = df['entries'].describe()  
print(summary_entries)  
```  

> **Tip:** `describe()` describes numeric columns by default. For text columns  
> you can pass `include='all'` or select the column and use `value_counts()`.  

## The `head` and `tail` functions  

`head(n)` returns the first `n` rows and `tail(n)` returns the last `n` rows.  
Neither function changes the DataFrame; they only show a part of it.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  

# Clean column names (this file has leading spaces in column names)  
df.columns = df.columns.str.strip()  

print(df.head(4))  
print('*******************************************')  
print(df.tail(4))  
```  

## Counting rows and columns  

The `count()` method counts **non-missing** values in each column. Sometimes a  
column has fewer values than the number of rows because some cells are empty.  
`len(df)` gives the number of rows and `len(df.columns)` the number of columns.  

```python  
import pandas as pd  

df = pd.read_csv('data/employees.csv')  

print(df.count())  
print(f'Number of columns: {len(df.columns)}')  
print(df.shape)  
```  

## Data type inference  

When Pandas reads data, it inspects the values and chooses a data type for each  
column automatically. This is called **type inference**.  

- whole numbers -> `int64`  
- numbers with decimals -> `float64`  
- text -> `str` in Pandas 3 (older versions called it `object`)  
- `True` / `False` -> `bool`  

```python  
import pandas as pd  

products_df = pd.read_csv('data/products.csv')  
print(products_df.dtypes)  
```  

If a number is mixed with text or has strange formatting, Pandas may read the  
whole column as text. Checking `.dtypes` early saves a lot of confusion later.  
The next article, [Cleaning data](cleaning.md), shows how to fix such columns.  

## Add a column  

To add a new column, assign a list (or a Series) to a new column name. The list  
must have the same length as the DataFrame.  

```python  
import pandas as pd  

data = [['Alex', 10], ['Ronald', 18], ['Jane', 33]]  
df = pd.DataFrame(data, columns=['Name', 'Age'])  

# Add a column  
df['Favourite colour'] = ['red', 'blue', 'black']  

print(df.head())  
```  

## Add a column at the beginning  

To place a column at the very start, one simple way is to create a Series with a  
name and combine it with the DataFrame using `pd.concat(..., axis=1)`.  

```python  
import pandas as pd  

data = [['Alex', 10], ['Ronald', 18], ['Jane', 33]]  
df = pd.DataFrame(data, columns=['Name', 'Age'])  

# Create a Series and convert it to a DataFrame with a proper column name  
ids = pd.Series([1, 2, 3], name='id')  
df = pd.concat([ids, df], axis=1)  

print(df.head())  
```  

`axis=1` means "join side by side as columns". Pandas matches the rows by their  
index; both here use the default index `0, 1, 2`.  

## Rename a column  

`rename(columns={...})` returns a new DataFrame with the renamed column. The  
original DataFrame is not changed.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

df2 = df.rename(columns={'id': 'product_id'})  
print(df2.head().to_string(index=False))  
```  

`to_string(index=False)` prints the table nicely without the numeric row index.  
It is handy for small examples.  

## Drop a column  

`drop(columns=[...])` removes the listed columns and returns a new DataFrame.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

df2 = df.drop(columns=['id'])  
print(df2.head().to_string(index=False))  
```  

## Extract rows and columns to a new CSV  

This example combines several basics: load a CSV, drop two columns, keep the  
first 50 rows, and save the result to a new CSV file.  

```python  
import pandas as pd  

df = pd.read_csv('data/countries.csv')  

# Remove columns we do not need  
df = df.drop(columns=['area', 'continent'])  

# Keep only the first 50 rows and save them  
df.iloc[:50].to_csv('countries_3c_50r.csv', index=False)  

print('Saved countries_3c_50r.csv')  
print(pd.read_csv('countries_3c_50r.csv').head())  
```  

- `.iloc[:50]` selects rows by position: from row 0 up to (but not including)  
  row 50.  
- `to_csv(..., index=False)` writes a CSV file without the unnamed row-number  
  column. Without `index=False`, the file gets an extra first column of row  
  numbers.  

## Change the index  

By default the index is `0, 1, 2, ...`. We can add one to every index label to  
start numbering from 1 instead of 0.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

df.index = df.index + 1  
print(df.head())  
```  

## Custom index  

We can also assign our own labels to the rows, for example short country codes.  

```python  
import pandas as pd  

data = {  
    'country': ['Brazil', 'Russia', 'India', 'China', 'South Africa'],  
    'capital': ['Brasilia', 'Moscow', 'New Delhi', 'Beijing', 'Pretoria'],  
    'area': [8.516, 17.10, 3.286, 9.597, 1.221],  
    'population': [200.4, 143.5, 1252, 1357, 52.98],  
}  

df = pd.DataFrame(data)  
print(df)  

print('------------------------------')  

df.index = ['BR', 'RU', 'IN', 'CH', 'SA']  
print(df)  
```  

> **Tip:** A custom index is useful when each row has a natural identifier.  
> Remember that `.loc['BR']` selects by label, while `.iloc[0]` selects the  
> first row by position, no matter what its label is.  

## Print without header or index  

Sometimes we want plain output without the header row or row numbers. Use  
`to_string(header=False, index=False)`.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

print(df.head(5).to_string(header=False, index=False))  
```  

## The `inplace` parameter  

Older Pandas tutorials often use `inplace=True`, for example  
`df.drop(columns=['area'], inplace=True)`. With `inplace=True`, the operation  
changes the original DataFrame directly and returns `None`. That can be confusing, and modern Pandas recommends avoiding it  
(the `inplace` option is even deprecated in several methods in Pandas 3).  

The clearer style is to assign the result to a variable:  

```python  
import pandas as pd  

df = pd.read_csv('data/countries.csv')  

# Return a new DataFrame; the original df stays unchanged  
europe = df.query("continent == 'Europe'")  

print(europe.shape)  # number of rows and columns in the new DataFrame  
print(df.shape)      # original DataFrame still has all rows  
```  

Use `df = df.drop(...)` or a new variable like `df2 = ...` when you want to keep  
the result. It is easier to read and easier to undo while experimenting.  

## The `axis` parameter  

The `axis` parameter appears in many Pandas methods. It tells Pandas which  
direction to work in:  

- **`axis=0`** (default): go down the rows, so the calculation is done **for  
  each column**.  
- **`axis=1`**: go across the columns, so the calculation is done **for each  
  row**.  

```python  
import pandas as pd  
import numpy as np  

# 3 rows, 4 columns with numbers 0..11  
df = pd.DataFrame(np.arange(12).reshape(3, 4), columns=['A', 'B', 'C', 'D'])  
df.index = df.index + 1  # row labels 1, 2, 3  

print(df)  

print('Mean of each row (axis=1):')  
print(df.mean(axis=1))  

print('Mean of each column (axis=0):')  
print(df.mean(axis=0))  

print('Mean of column A:')  
print(df['A'].mean())  

print('Mean of the third row (iloc[2]):')  
print(df.iloc[2].mean())  
```  

The table is:  

```text  
   A  B   C   D  
1  0  1   2   3  
2  4  5   6   7  
3  8  9  10  11  
```  

- `df.mean(axis=1)` gives one value per row: `1.5`, `5.5`, `9.5`.  
- `df.mean(axis=0)` gives one value per column: `4.0`, `5.0`, `6.0`, `7.0`.  
- `df['A'].mean()` selects one column first, then calculates its mean: `4.0`.  
- `df.iloc[2]` selects the third row (position 2 starts at 0), whose mean is  
  `9.5`.  

## Basic statistics  

A Series has convenient methods for common statistics: `mean`, `std`, `min`,  
`max`, and `sum`.  

```python  
import pandas as pd  
import numpy as np  

df = pd.DataFrame(np.arange(0, 1200, 2), columns=['A'])  

print(f'mean: {df["A"].mean()}')  
print(f'std:  {df["A"].std()}')  
print(f'min:  {df["A"].min()}')  
print(f'max:  {df["A"].max()}')  
print(f'sum:  {df["A"].sum()}')  
```  

Python's built-in functions like `sum()`, `min()`, `max()`, and `len()` also work  
on a Series. They are useful when you already know Python and want a quick  
result.  

```python  
import pandas as pd  
import numpy as np  

# A fixed random seed makes the generated numbers repeatable  
rng = np.random.default_rng(42)  
sample = rng.integers(low=0, high=12000, size=100)  

df = pd.DataFrame(sample, columns=['A'])  

print(f'sum: {sum(df["A"])}')  
print(f'min: {min(df["A"])}')  
print(f'max: {max(df["A"])}')  
print(f'len: {len(df["A"])}')  
```  

## Export to CSV  

`to_csv` writes a DataFrame to a CSV file. Use `index=False` to avoid writing the  
row numbers as an extra column.  

```python  
import pandas as pd  

data = [['Alex', 10], ['Ronald', 18], ['Jane', 33]]  
df = pd.DataFrame(data, columns=['Name', 'Age'])  

df.to_csv('people_export.csv', index=False)  

# Read it back to check what was saved  
print(pd.read_csv('people_export.csv'))  
```  

## Transform to dictionary  

Sometimes we need to convert a DataFrame into a Python dictionary, for example  
to send data as JSON. `to_dict` supports several orientations; each orientation  
organizes the same data differently.  

```python  
import pandas as pd  

data = [['Alex', 10], ['Ronald', 18], ['Jane', 33]]  
df = pd.DataFrame(data, columns=['Name', 'Age'])  

for orient in ['list', 'dict', 'records', 'index', 'split', 'tight']:  
    print(orient, '->', df.to_dict(orient=orient))  

print('series ->', df.to_dict(orient='series'))  
```  

The most useful orientations:  

- `records`: a list of dictionaries, one dictionary per row. This is the most  
  common format when serializing rows (for example as JSON records).  
- `list`: a dictionary of lists, one list per column.  
- `dict`: a dictionary of dictionaries, keyed by column and then by row index.  
- `index`: a dictionary keyed by row index.  
- `series`: values are Pandas `Series` objects.  
- `split`, `tight`: compact internal formats used for round-tripping data.  

## Sort by column (quick example)  

Sorting has its own article in [sorting.md](sorting.md), but here is a quick  
taste. `sort_values` returns a new DataFrame sorted by the given column.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

sorted_df = df.sort_values(by='Country', ascending=False)  
print(sorted_df.to_string(index=False))  
```  

## Quick summary  

- Create a table with `pd.DataFrame(data, columns=[...])`.  
- Load a CSV with `pd.read_csv('data/file.csv')`.  
- Inspect data with `head()`, `tail()`, `info()`, `describe()`, `shape`, and  
  `dtypes`.  
- Use `df['column']` for a column, `rename` to rename, `drop(columns=...)` to  
  remove, and `to_csv` to save.  
- Hide the index in output with `.to_string(index=False)` and when saving use  
  `index=False`.  
- `axis=0` works per column (down rows); `axis=1` works per row (across columns).  
- Prefer reassigning results (`df = df.drop(...)`) over `inplace=True`.  
- `to_dict` converts a DataFrame into several dictionary layouts; `records` is  
  the most common one for row-based data.  
