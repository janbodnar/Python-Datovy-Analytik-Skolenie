# Pandas  

**Pandas** is the most popular Python library for working with tabular data:  
tables with rows and columns, similar to a spreadsheet or a SQL table. It is  
used every day for practical, real-world data analysis: reading files,  
inspecting data, cleaning it, filtering rows, sorting, grouping, and preparing  
data for charts.  

This folder is a beginner-friendly guide. Every article starts with a short  
introduction, explains one idea at a time, and shows small runnable examples.  
You do not need to read everything at once — follow the learning path below.  

## The two main objects  

- **`DataFrame`** — a table made of rows and columns. Each column has a name  
  and its own data type. Think of it as a sheet in Excel or a table in SQL.  
- **`Series`** — a single column (a one-dimensional list of values with an  
  index). A DataFrame is made of Series columns.  

A DataFrame has a **row index** (labels for rows, by default `0, 1, 2, ...`) and  
**column names**. Both are called *labels*, and Pandas can select data either by  
label (`.loc`) or by numeric position (`.iloc`).  

## Install Pandas  

```bash  
pip install pandas numpy  
```  

Some articles use extra libraries. Install them only when you need them:  

| Library | Needed for |  
|---|---|  
| `matplotlib` | plotting charts (`charts.md`) |  
| `openpyxl` | reading and writing Excel files (`import.md`) |  
| `lxml`, `html5lib`, `beautifulsoup4` | reading HTML and XML (`import.md`) |  
| `requests` | downloading JSON and API data (`import.md`) |  
| `sqlalchemy`, `psycopg2-binary`, `python-decouple` | PostgreSQL examples (`import.md`) |  
| `yfinance` | Yahoo stock data (`import.md`) |  

```bash  
pip install matplotlib openpyxl lxml html5lib beautifulsoup4 requests  
pip install sqlalchemy psycopg2-binary python-decouple yfinance  
```  

Examples were tested with Pandas 3.1.  

## How to run the examples  

Run the examples **from the project root** — the folder that contains `pandas/`  
and `data/`. For example, save an example as `my_example.py` in the project root  
and run:  

```bash  
python my_example.py  
```  

All examples read files using paths such as `data/products.csv`, so the paths  
work from the project root. Examples are standalone: copy one code block, run  
it, then change the values or columns to see what happens.  

When a code example prints a result, the `#` comments show what you should  
roughly see. Some outputs are shortened with `.head()` because printing hundreds  
of rows is not useful for learning.  

## Data files used in the examples  

The `data/` folder contains the CSV, Excel, JSON, XML, and HTML files used in  
this guide:  

| File | What is inside |  
|---|---|  
| `data/products.csv` | 77 products: `id`, `product_name`, `category`, `unit_price`, `units_in_stock` |  
| `data/employees.csv` | 1000 employees with names, dates, salaries, and teams |  
| `data/countries.csv` | 175 countries with capitals, population, area, and continent |  
| `data/military_spending.csv` | 15 countries with military spending and GDP |  
| `data/titanic.csv` | 891 Titanic passengers: class, sex, age, fare, survival, and more |  
| `data/mock_data.csv` | 1000 generated records with some missing values |  
| `data/users.xlsx` | 20 users in an Excel file |  
| `data/users.csv`, `users.json`, `users.xml`, `users.html` | Same 5 users in four simple file formats |  
| `data/people_dates.csv` | 3 records with a custom date format |  
| `data/people_missing.csv` | 4 records with missing values |  

> **Note:** `data/military_spending.csv` has column names with leading spaces,  
> such as `' Country'` and `' Amount (Bn. $)'`. The articles show how to clean  
> those names with `df.columns = df.columns.str.strip()`.  

## Learning path  

Read the articles in this order:  

| # | Article | What you will learn |  
|---|---|---|  
| 1 | [Basics](basics.md) | Create, load, inspect, and change DataFrames; columns, index, basic statistics, axis, export |  
| 2 | [Cleaning data](cleaning.md) | Data types, converters, `Decimal` for money, date parsing, column name cleanup, missing values |  
| 3 | [Selections](selections.md) | Select rows and columns with `[]`, `.loc`, `.iloc`, `.take`, `.isin`, and drop data |  
| 4 | [Filtering](filter.md) | Keep rows matching conditions: boolean masks, `&` and `\|`, `query`, text search, missing values |  
| 5 | [Sorting](sorting.md) | Sort by one or more columns, sort by index, custom category order, missing values |  
| 6 | [Groups](groups.md) | `groupby`: split data into groups and calculate results per group |  
| 7 | [Import data](import.md) | Read and write CSV, JSON, XML, HTML, Excel, SQLite, PostgreSQL, and web APIs |  
| 8 | [Titanic dataset](titanic.md) | Put everything together in a real data analysis case study |  
| 9 | [Charts](charts.md) | Quick charts from DataFrames; points to the full [Charts guide](../charts/README.md) |  

## How the articles are written  

Each article follows the same simple pattern:  

1. A short introduction explaining what the feature is and when to use it.  
2. A small code example with comments.  
3. An explanation of what happens line by line.  
4. A tip, common mistake, or expected output.  
5. A summary of the most important points.  

## Good habits for beginners  

- Start every new dataset with `df.head()`, `df.info()`, and `df.shape` to see  
  what you are working with.  
- Run examples from the project root and always use `data/...` paths.  
- Prefer assigning the result to a new variable (`df2 = df.drop(...)`) instead  
  of relying on `inplace=True`. Modern Pandas recommends this and some `inplace`  
  options are being deprecated.  
- Do not change your original DataFrame by accident — make a copy with  
  `df.copy()` when experimenting.  
- When something does not work, check the column name first (spaces and capital  
  letters matter), then check the data type.  
- Use `print(df.dtypes)` to see whether a number was read as text.  
