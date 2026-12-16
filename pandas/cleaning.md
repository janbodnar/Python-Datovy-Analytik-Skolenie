# Cleaning data  

Real data is rarely perfect. Columns can have the wrong data type, dates are  
often stored as text, values are missing, and column names can contain extra  
spaces. In this article we learn how to fix these common problems in Pandas.  

We cover:  

1. Data types and type inference  
2. Converters in `pd.read_csv`  
3. Using `Decimal` for money  
4. Parsing custom date formats  
5. Missing values (`isna`, `dropna`, `fillna`)  
6. Cleaning column names  

## Data types  

Every column in a DataFrame has a **data type** (dtype). The data type tells  
Pandas what kind of values the column contains and what operations are allowed.  

```python  
import pandas as pd  

df = pd.read_csv('data/products.csv')  

print(df.dtypes)  
```  

Expected types:  

- `id` -> `int64`  
- `product_name`, `category` -> `str` (Pandas 3; older versions show `object`)  
- `unit_price` -> `float64`  
- `units_in_stock` -> `int64`  

> **Why types matter:** you cannot calculate an average of a column that Pandas  
> read as text. If numbers are mixed with symbols (for example `"$18.00"`), the  
> column becomes text and needs cleaning before math.  

## Converters in `pd.read_csv`  

A **converter** is a function that runs on each value of a chosen column while  
the CSV is being read. It is a clean way to transform a column during loading.  

```python  
import pandas as pd  
from decimal import Decimal  


def to_decimal(value):  
    return Decimal(value)  


# Convert unit_price to Decimal while reading the CSV  
products_df = pd.read_csv(  
    'data/products.csv',  
    converters={'unit_price': to_decimal},  
)  

print(products_df.dtypes)  
print(products_df['unit_price'].mean())  
```  

The `converters` argument is a dictionary: the key is the column name and the  
value is the function to apply. Here every `unit_price` text value is passed to  
`to_decimal` and stored as a `Decimal` object.  

Because `Decimal` is not a native Pandas numeric dtype, the column dtype shows  
`object`. You can still use many Pandas operations, but if you plan to plot the  
column, convert the final values to floats first (`.astype(float)`), as the  
charts guides explain.  

## Using Decimal for money  

`Decimal` avoids the small rounding errors that float numbers sometimes have  
with money. For example, `0.1 + 0.2` in float is not exactly `0.3`, while with  
`Decimal` it is exact.  

Let us calculate potential sales for each product: `unit_price * units_in_stock`,  
then sum the results.  

```python  
import pandas as pd  
from decimal import Decimal  

# Convert the money column to Decimal while reading  
products_df = pd.read_csv(  
    'data/products.csv',  
    converters={'unit_price': Decimal},  
)  

# Multiply price by stock for every row at once  
products_df['total_sales'] = products_df['unit_price'] * products_df['units_in_stock']  

# Sum the column; the result is a Decimal  
total_potential_sales = products_df['total_sales'].sum()  

print('Total potential sales: $', total_potential_sales)  
print(type(total_potential_sales))  # <class 'decimal.Decimal'>  
```  

Why does `unit_price` not need brackets like `products_df['unit_price']` in  
`converters={'unit_price': Decimal}`? Because `Decimal` itself is a callable  
class — calling `Decimal('18.0')` converts the string to a decimal number. It is  
the same as our `to_decimal` function from the previous example.  

> **Tip:** Use `Decimal` when exact money calculations matter (invoices,  
> accounting). Use normal floats for statistical work and charts unless you  
> specifically need decimal precision.  

## Parse a custom date format  

Dates in CSV files are often stored as text like `12-04-2023`. A converter can  
turn them into real `datetime` objects so we can sort by date, compare dates,  
and extract years or months.  

The file `data/people_dates.csv` looks like this:  

```text  
id,name,join_date  
1,John Doe,12-04-2023  
2,Jane Smith,11-03-2023  
3,Bob Johnson,10-02-2023  
```  

The format is day-month-year (`%d-%m-%Y`). `datetime.strptime` parses text using  
a format string.  

```python  
import pandas as pd  
from datetime import datetime  


def parse_date(value):  
    return datetime.strptime(value, '%d-%m-%Y')  


df = pd.read_csv(  
    'data/people_dates.csv',  
    converters={'join_date': parse_date},  
)  

print(df)  
print(df.dtypes)  
```  

Format codes used in the example:  

- `%d` — day of the month (01 to 31)  
- `%m` — month (01 to 12)  
- `%Y` — four-digit year (2023)  

After parsing, `join_date` has type `datetime64`, not text.  

> **Alternative:** Pandas also has a direct function:  
> `df['join_date'] = pd.to_datetime(df['join_date'], format='%d-%m-%Y')`.  
> Both approaches work; converters are handy when the parsing happens while  
> reading the file.  

## Missing values  

Missing values are empty cells in a table. Pandas represents them as `NaN`  
(Not a Number) for numeric columns and `NaN`/`NaT` for other types. Many  
calculations skip missing values automatically, but you should always check how  
many there are.  

The file `data/people_missing.csv` has missing values in `Age` and `City`:  

```text  
Name,Age,City  
Alex,10,New York  
Ronald,18,  
Jane,,Los Angeles  
Laura,25,Chicago  
```  

### Check for missing values  

`isna()` (or its old name `isnull()`) returns `True` for every missing cell.  
Summing it per column gives the number of missing values in each column.  

```python  
import pandas as pd  

df = pd.read_csv('data/people_missing.csv')  

print(df)  
print(df.isna())          # True/False table  
print(df.isna().sum())    # number of missing values per column  
```  

### Drop rows with missing values  

`dropna()` removes rows containing at least one missing value. Use  
`subset=[...]` to check only specific columns.  

```python  
import pandas as pd  

df = pd.read_csv('data/people_missing.csv')  

# Drop only rows where Age is missing  
df_with_age = df.dropna(subset=['Age'])  
print(df_with_age)  

print('----------------')  

# Drop every row that has any missing value  
df_complete = df.dropna()  
print(df_complete)  
```  

In this example:  

- `Ronald` has a missing `City` and `Jane` has a missing `Age`.  
- `dropna(subset=['Age'])` removes only Jane and keeps Ronald.  
- `dropna()` removes both Jane and Ronald.  

### Fill missing values  

Instead of dropping rows, we can replace missing values with something  
meaningful using `fillna()`. You can pass a dictionary to give a different  
replacement for each column.  

```python  
import pandas as pd  

df = pd.read_csv('data/people_missing.csv')  
print('Original DataFrame:')  
print(df)  

# Fill missing City with "Unknown" and missing Age with 0  
df_filled = df.fillna({'Age': 0, 'City': 'Unknown'})  
print('\nDataFrame after filling missing values:')  
print(df_filled)  
```  

> **Careful:** `0` is easy to demonstrate, but ask yourself whether zero makes  
> sense for your data. For an age column, the average or median age is often more  
> reasonable than zero. For numbers, you can use, for example,  
> `df['Age'].fillna(df['Age'].mean())`.  

### Fill missing values and convert the type  

After filling missing ages, the `Age` column may still be `float64` (because  
`NaN` needs floats). `astype(int)` converts it to whole numbers once there are no  
missing values left.  

```python  
import pandas as pd  

df = pd.read_csv('data/people_missing.csv')  

df['Age'] = df['Age'].fillna(df['Age'].mean()).astype(int)  
print(df)  
print(df.dtypes)  
```  

## Clean extra spaces in column names  

Sometimes CSV headers contain leading or trailing spaces. You cannot see them  
when printing, but they cause trouble when selecting columns:  
`df['Country']` fails if the real name is `' Country'`.  

The `data/military_spending.csv` file has this problem. The `str.strip()` method  
removes extra spaces from the start and end of each column name.  

```python  
import pandas as pd  

df = pd.read_csv('data/military_spending.csv')  

print('Before:', list(df.columns))  

df.columns = df.columns.str.strip()  

print('After: ', list(df.columns))  

# Now we can use clean names  
print(df[['Country', 'Amount (Bn. $)']].head())  
```  

The same idea works for text values: `df['country'].str.strip()` removes spaces  
around values in a column.  

## Quick summary  

- Check column types with `df.dtypes`; numbers stored as text cannot be averaged  
  until converted.  
- `converters={'column': function}` transforms values while reading a CSV.  
- Use `Decimal` for exact money calculations; keep floats for charts and  
  statistics.  
- Parse text dates with `datetime.strptime` or `pd.to_datetime(..., format=...)`.  
- Find missing values with `df.isna().sum()`.  
- Remove missing rows with `dropna()` or `dropna(subset=[...])`.  
- Replace missing values with `fillna(...)`.  
- Clean column names with `df.columns = df.columns.str.strip()`.  
