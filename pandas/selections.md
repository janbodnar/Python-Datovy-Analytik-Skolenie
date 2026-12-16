# Selections  

In this article we learn how to select parts of a DataFrame:  

- select columns,  
- select rows and columns by **label** with `.loc`,  
- select rows and columns by **position** with `.iloc`,  
- select by a list of positions with `.take`,  
- filter rows with `.isin` and combine conditions with `|`,  
- remove rows or columns with `.drop`.  

> **Label vs position:** Labels are the names in the index or columns (for  
> example row label `5` or column `'Country'`). Positions are integer offsets  
> starting at `0` (the first row is position `0`, the second is position `1`).  
> `.loc` uses labels; `.iloc` uses positions.  

Some examples use `data/military_spending.csv`, which has leading spaces in its  
column names. We clean them with `df.columns = df.columns.str.strip()`, as shown  
in the examples below. After that, `'Country'` and `'Amount (Bn. $)'` work like  
normal column names.  

## Selecting columns  

A single pair of brackets with one column name returns a **Series**. Two pairs  
of brackets with a list of column names returns a **DataFrame** (a small table).  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

print(df.columns)  

# A single column is a Series  
print(df['Country'].head())  

# A list of columns is a DataFrame  
print(df[['Country', 'GDP']].head())  
```  

## Slicing rows with brackets  

For a quick slice of consecutive rows, you can use `df[start:stop]`. The start  
is included and the stop is excluded, just like Python lists. This works nicely  
when the index is the default `0, 1, 2, ...`.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

# Rows at positions 2, 3, ..., 11 (row 12 is excluded)  
print(df[2:12].to_string(index=False))  
```  

When you want to be explicit that you are using positions, use `.iloc` instead  
(shown below). `.iloc[2:12]` does the same thing and is never ambiguous.  

## The `.loc` function (label-based)  

`.loc` selects rows and columns using **labels**. The syntax is  
`df.loc[rows, columns]`. The row and column parts are optional, but the comma is  
needed when you select both.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

print(df.columns)  

# All rows, only the Country column (still a DataFrame because of the list)  
print(df.loc[:, ['Country']].to_string(index=False))  
```  

The colon `:` means "all rows". `['Country']` is a list with one column name, so  
the result is a DataFrame. If you wrote `df.loc[:, 'Country']`, you would get a  
Series.  

### Selecting with conditions  

You can give `.loc` a condition that returns `True` or `False` for each row.  
Only the rows where the condition is `True` are kept.  

```python  
import pandas as pd  

df = pd.read_csv('data/employees.csv')  

# Keep employees with salary between 10000 and 50000  
data = df.loc[(df['Salary'] > 10000) & (df['Salary'] < 50000)]  

print(len(data))  # number of matching rows  
print(data.head(15).to_string(index=False))  
```  

Notice the parentheses around each condition and the `&` operator for "AND".  
The next article, [Filtering](filter.md), explains this in much more detail.  

### Label slices are inclusive  

With `.loc`, a slice like `df.loc[2:5]` includes both labels `2` and `5`. That is  
different from Python lists and `.iloc`, where the stop position is excluded.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

# Includes rows with labels 2, 3, 4, and 5  
print(df.loc[2:5, ['Country', 'GDP']])  
```  

## The `.iloc` function (position-based)  

`.iloc` selects rows and columns by **integer position**. Positions start at 0.  
In a slice, the stop position is excluded: `0:6` means positions `0, 1, 2, 3,  
4, 5` (six rows).  

```python  
import pandas as pd  

df = pd.read_csv('data/employees.csv')  

print(df.columns.tolist())  
print('--------------------------------------')  

# First six rows  
print(df.iloc[0:6])  
print('--------------------------------------')  

# All rows, first two columns  
print(df.iloc[:, 0:2])  
print('--------------------------------------')  

# Specific rows and columns by position  
# Rows at positions 0, 3, 6, 24 and columns at positions 0, 5, 7  
# (First Name, Bonus %, Team)  
print(df.iloc[[0, 3, 6, 24], [0, 5, 7]])  
print('--------------------------------------')  

# First five rows, columns at positions 5, 6, 7  
# (Bonus %, Senior Management, Team)  
print(df.iloc[:5, 5:8])  
```  

Remember:  

- `df.iloc[0]` is the first row.  
- `df.iloc[:, 0]` is the first column (all rows).  
- `df.iloc[[0, 3, 6]]` selects particular rows.  
- `df.iloc[:, [0, 5, 7]]` selects particular columns.  
- The stop value in a slice is not included: `5:8` selects columns 5, 6, and 7.  

## The `.take` function  

`take` selects rows or columns by a list of integer positions. With `axis=1` it  
selects columns; with the default `axis=0` it selects rows.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  
df.columns = df.columns.str.strip()  

# Select columns at positions 1, 2, and 3  
df_c = df.take([1, 2, 3], axis=1)  

print(df_c.head().to_string(index=False))  
```  

`take` is useful when you already have a list of integer positions. For simple  
label selection, `.loc` is usually more readable.  

## The `isin` function  

`isin([...])` checks whether each value is one of the values in the given list.  
It returns `True` or `False` for each row, which we use to filter the DataFrame.  

```python  
import pandas as pd  

df = pd.read_csv('data/employees.csv')  

# Keep employees whose team is Marketing or Finance  
res = df.loc[df['Team'].isin(['Marketing', 'Finance'])]  
print(len(res))  # number of matching employees  
print(res.head(10).to_string(index=False))  
```  

## Combining conditions with OR (`|`)  

Use `|` for "OR" and `&` for "AND". Always put each condition in parentheses!  
Without parentheses the comparison operators do not bind the way you expect.  

```python  
import pandas as pd  

df = pd.read_csv('data/employees.csv')  

# First, only Finance  
finance = df.loc[df['Team'] == 'Finance']  
print(finance.head(5))  

print('---------------------------------')  

# Finance OR Legal, with parentheses around each condition  
finance_or_legal = df[(df['Team'] == 'Finance') | (df['Team'] == 'Legal')]  
print(finance_or_legal.tail(10))  
```  

The same filter can be written more compactly with `isin`:  

```python  
import pandas as pd  

df = pd.read_csv('data/employees.csv')  

res = df[df['Team'].isin(['Finance', 'Legal'])]  
print(len(res))  
```  

## The `drop` function  

`drop` removes rows or columns. `axis=1` means columns, and `axis=0` means rows.  
The result is a new DataFrame; the original one is not modified unless you  
assign it back.  

```python  
import pandas as pd  
import numpy as np  

df = pd.DataFrame(np.arange(16).reshape(4, 4), columns=['A', 'B', 'C', 'D'])  
df.index = df.index + 1  # row labels 1, 2, 3, 4  

print(df)  
print('----------------------------------------')  

# Remove columns A and B  
df2 = df.drop(['A', 'B'], axis=1)  
print(df2)  
print('----------------------------------------')  

# Remove rows with labels 2 and 3  
df3 = df.drop([2, 3], axis=0)  
print(df3)  
```  

`df.drop(columns=['A', 'B'])` is the same as `df.drop(['A', 'B'], axis=1)` and  
is often easier to read. For rows, `df.drop(index=[2, 3])` is the explicit  
version of `axis=0`.  

## Quick summary  

| Task | Example |  
|---|---|  
| One column (Series) | `df['Country']` |  
| Several columns (DataFrame) | `df[['Country', 'GDP']]` |  
| First two rows by position | `df.iloc[:2]` |  
| Row and column by label | `df.loc[0, 'Country']` |  
| First column by position | `df.iloc[:, 0]` |  
| Columns by index list | `df.take([1, 2, 3], axis=1)` |  
| Rows where team is in a list | `df[df['Team'].isin(['A', 'B'])]` |  
| Combine conditions | `df[(df['A'] > 1) & (df['B'] < 5)]` |  
| Remove columns | `df.drop(columns=['A', 'B'])` |  
| Remove rows by label | `df.drop([2, 3])` |  

- `.loc` uses labels; `.iloc` uses positions starting from 0.  
- `.loc` label slices include the stop label; `.iloc` slices exclude the stop  
  position.  
- Use parentheses around every condition when combining with `&` or `|`.  
