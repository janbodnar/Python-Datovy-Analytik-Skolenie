# Cleaning data step by step

Real data is messy. People type names in different ways, forget to fill in
fields, copy rows twice, and use the wrong format for dates. Before we can
analyse data, we have to **clean** it.

In this tutorial we clean one small file, `data/employees2.csv`, step by step.
Each section fixes **one** problem:

1. Look at the raw file
2. Load a broken CSV file
3. First inspection
4. Remove duplicate rows
5. Clean text columns
6. Fix email addresses
7. Convert dates
8. Find invalid values
9. Fill missing values
10. Final checks
11. Save the clean data
12. The complete script
13. Optional: Data Wrangler in VS Code

> **Tip:** Run the code in a Jupyter notebook or in an interactive Python
> session. Then you can run one small step at a time and look at the result
> before you move on.

## The dataset

The file `data/employees2.csv` has **50 rows** and **10 columns**:

| Column | Meaning |
|---|---|
| `id` | employee number |
| `first_name`, `last_name` | employee name |
| `email` | work email |
| `age` | age in years |
| `gender` | `Male` or `Female` |
| `city` | office city |
| `join_date` | the day the employee joined the company |
| `salary` | yearly salary in dollars |
| `department` | department name |

The file contains these problems:

- two rows that break the CSV format
- duplicate employees
- inconsistent text (`engineering`, `ENGINEERING `, `new york`, `F`, `male`)
- emails with extra spaces, capital letters, and one invalid address
- dates stored as text
- impossible or suspicious values (an age of 380, a salary of 6900)
- missing names, ages, and a missing city

We find and fix all of them.

## Step 1: Look at the raw file

Before writing any code, open the CSV file in a text editor and look at it.
A CSV file is plain text. Every line is one row, and commas separate the values.

Most lines look like this:

```
1,John,Smith,john.smith@email.com,34,Male,New York,2020-01-15,75000,Engineering
```

That is 10 values for 10 columns. Now look at the line for employee 22:

```
22,Michelle,Carter,mcarter@email.com,29,Female,San Francisco,2020-01,15,82000,Marketing
```

The date was typed as `2020-01,15` instead of `2020-01-15`. The comma splits
the date into two values, so this line has **11** values. Employee 24 has the
same problem (`2021-03,20`).

> **Lesson:** a quick look at the raw file often shows problems that are hard
> to see later.

## Step 2: Load a broken CSV file

Let's try to load the file in the usual way:

```python
import pandas as pd

df = pd.read_csv('data/employees2.csv')
```

Pandas stops with an error:

```
ParserError: Error tokenizing data. C error: Expected 10 fields in line 23, saw 11
```

Pandas expects 10 values on each line (one for each column in the header).
Line 23 of the file (employee 22) has 11.

### Option A: skip the bad lines

The `on_bad_lines='skip'` option tells Pandas to ignore broken lines:

```python
import pandas as pd

df = pd.read_csv('data/employees2.csv', on_bad_lines='skip')

print(df.shape)
```

```
(48, 10)
```

The file loads, but we **lost two employees**. That is usually not what we
want.

### Option B: repair the bad lines while reading

We can give `on_bad_lines` our own function instead. Pandas calls it for each
broken line and passes the line as a list of values. The function returns the
repaired list.

In a broken line, the values at positions 7 and 8 are the two halves of the
date (`'2020-01'` and `'15'`). We join them with a `-`:

```python
import pandas as pd


def fix_date(fields):
    # fields[7] = '2020-01', fields[8] = '15'  ->  '2020-01-15'
    return fields[:7] + [fields[7] + '-' + fields[8]] + fields[9:]


df = pd.read_csv('data/employees2.csv', on_bad_lines=fix_date, engine='python')

print(df.shape)
print(df.loc[df['id'].isin([22, 24]), ['id', 'join_date']])
```

```
(50, 10)
    id   join_date
21  22  2020-01-15
23  24  2021-03-20
```

All 50 rows are loaded and the two dates are correct.

> **Note:** A custom function in `on_bad_lines` only works with
> `engine='python'`. The default engine is faster, but it does not support it.

> **Another option:** you can also fix the two lines by hand in a text editor.
> For two lines, that is fine. For thousands of files, code is better.

## Step 3: First inspection

From now on, every step starts with the loaded `df`. First, we get an overview.

```python
df.info()
```

```
<class 'pandas.DataFrame'>
RangeIndex: 50 entries, 0 to 49
Data columns (total 10 columns):
 #   Column      Non-Null Count  Dtype
---  ------      --------------  -----
 0   id          50 non-null     int64
 1   first_name  49 non-null     str
 2   last_name   48 non-null     str
 3   email       50 non-null     str
 4   age         46 non-null     float64
 5   gender      50 non-null     str
 6   city        49 non-null     str
 7   join_date   50 non-null     str
 8   salary      50 non-null     int64
 9   department  50 non-null     str
dtypes: float64(1), int64(2), str(7)
memory usage: 4.0 KB
```

What does this tell us?

- **Non-Null Count** below 50 means missing values: `first_name`, `last_name`,
  `age`, and `city`.
- `age` is `float64`, not a whole number. Pandas uses floats because the
  column contains missing values (`NaN` is a float).
- `join_date` is `str` (text), not a date.

> **Note:** Pandas 3 shows text columns as `str`. Older versions show `object`.

To count the missing values in each column:

```python
print(df.isna().sum())
```

```
id            0
first_name    1
last_name     2
email         0
age           4
gender        0
city          1
join_date     0
salary        0
department    0
dtype: int64
```

We write down these numbers and come back to them in Step 9.

## Step 4: Remove duplicate rows

A **duplicate** is a row that describes the same thing as another row.
The `duplicated` method marks duplicate rows with `True`.

```python
print(df.duplicated().sum())
```

```
0
```

Zero duplicates? But employees 1, 3, and 31 are all John Smith with the same
email, age, city, and salary. The problem is the `id` column: each copy got a
different `id`, so the rows are not *exactly* equal.

We tell Pandas to compare all columns **except** `id`, using the `subset`
parameter:

```python
cols = df.columns.drop('id')

print(df.duplicated(subset=cols).sum())
print(df[df.duplicated(subset=cols, keep=False)][['id', 'first_name', 'last_name', 'email']])
```

```
2
    id first_name last_name                 email
0    1       John     Smith  john.smith@email.com
2    3       John     Smith  john.smith@email.com
30  31       John     Smith  john.smith@email.com
```

`keep=False` marks *all* copies, so we can see the whole group. Now we remove
the duplicates and keep the first copy:

```python
df = df.drop_duplicates(subset=cols, keep='first')

print(df.shape)
```

```
(48, 10)
```

> **Careful:** employee 23 is Daniel Smith. He has the same age, city, date,
> and salary as John Smith, but a different name and email. He is a different
> person, so we keep him. Do not remove rows just because *some* columns match.

## Step 5: Clean text columns

Computers treat `Engineering`, `engineering`, and `ENGINEERING ` as three
different values. Let's look at the `department` column:

```python
print(df['department'].value_counts())
```

```
department
Engineering         12
Marketing            7
Design               7
HR                   6
Sales                5
Finance              5
Customer Support     3
engineering          1
ENGINEERING          1
 marketing           1
Name: count, dtype: int64
```

There are three problems: small letters, capital letters, and extra spaces
(`' marketing'` and `'ENGINEERING '`).

### Remove extra spaces and fix capital letters

- `str.strip()` removes spaces at the start and end of each value.
- `str.title()` writes the first letter of each word in capitals.

```python
df['department'] = df['department'].str.strip().str.title()

print(df['department'].value_counts())
```

```
department
Engineering         14
Marketing            8
Design               7
Hr                   6
Sales                5
Finance              5
Customer Support     3
Name: count, dtype: int64
```

Much better, but look at `Hr`. `title()` also changed the correct value `HR`.
We fix it with `replace`:

```python
df['department'] = df['department'].replace({'Hr': 'HR'})
```

> **Lesson:** always check the result after a cleaning step. A fix for one
> problem can create another.

### The city column

`unique` lists each distinct value once:

```python
print(df['city'].unique())
```

The list contains both `'New York'` and `'new york'`, and `nan` (a missing
city). The same fix works here:

```python
df['city'] = df['city'].str.strip().str.title()
```

The missing value stays missing. We fill it in Step 9.

### The gender column

```python
print(df['gender'].value_counts())
```

```
gender
Female    24
Male      22
male       1
F          1
Name: count, dtype: int64
```

`F` is not a capital-letter problem, so `title()` cannot fix it. We use a
**mapping**: a dictionary that says which value replaces which.

```python
df['gender'] = df['gender'].replace({'male': 'Male', 'F': 'Female'})

print(df['gender'].value_counts())
```

```
gender
Female    25
Male      23
Name: count, dtype: int64
```

## Step 6: Fix email addresses

Let's look at three suspicious emails:

```python
print(df.loc[df['id'].isin([10, 30, 40]), ['id', 'email']])
```

```
    id               email
9   10   Lisa.A@Email.com
29  30  ewilson@email.com
39  40        callen@email
```

- Employee 10 has spaces around the email and capital letters.
- Employee 30 has a space at the end. You cannot see it in the output, but it
  is there.
- Employee 40 has no domain ending such as `.com`.

### Spaces and capital letters

Emails are not case-sensitive, so the common practice is to store them in
small letters:

```python
df['email'] = df['email'].str.strip().str.lower()
```

### Check the email format

To find invalid emails, we use a **regular expression**. It is a pattern that
describes what valid text looks like. This simple pattern means
"letters, digits, or dots, then `@`, then a name, a dot, and an ending":

```python
pattern = r'^[\w.]+@\w+\.[a-z]+$'

valid = df['email'].str.match(pattern)

print(df.loc[~valid, ['id', 'first_name', 'last_name', 'email']])
```

```
    id first_name last_name         email
39  40  Charlotte     Allen  callen@email
```

`~` means "not", so `~valid` selects the rows that do **not** match.

We cannot guess the correct email. Maybe it is `callen@email.com`, maybe
something else. The honest solution is to **flag** the row so that a person can
check it later. We create a new column for that:

```python
df['needs_review'] = ~valid
```

> **Note:** real email validation is very complex. This pattern is good enough
> to catch obvious mistakes, not to prove that an email exists.

## Step 7: Convert dates

`join_date` is text. Text dates cannot be compared or sorted by time, and you
cannot calculate with them. `pd.to_datetime` turns text into real dates:

```python
df['join_date'] = pd.to_datetime(df['join_date'], format='%Y-%m-%d')

print(df['join_date'].dtype)
print(df['join_date'].min(), df['join_date'].max())
```

```
datetime64[us]
2016-04-10 00:00:00 2022-07-18 00:00:00
```

`format='%Y-%m-%d'` says "year-month-day". If any value had a different
format, Pandas would raise an error. That helps you find bad dates. With
`errors='coerce'`, bad dates become `NaT` (missing date) instead.

Now we can do things like this:

```python
# Employees who joined in 2022
print(df[df['join_date'].dt.year == 2022][['first_name', 'last_name', 'join_date']])
```

## Step 8: Find invalid values

A value can be present and still be wrong. We check whether numbers are
**realistic**.

### Age

`describe` shows a statistical summary:

```python
print(df['age'].describe())
```

```
count     44.000000
mean      40.659091
std       52.537890
min       26.000000
25%       29.000000
50%       32.000000
75%       36.000000
max      380.000000
Name: age, dtype: float64
```

A maximum age of 380 is impossible. Let's find the row:

```python
print(df.loc[(df['age'] < 18) | (df['age'] > 70), ['id', 'first_name', 'last_name', 'age']])
```

```
    id first_name last_name    age
44  45      Henry     Brown  380.0
```

It was probably meant to be 38, but we cannot be sure. We treat the value as
**unknown**: we replace it with a missing value and fill it in the next step,
like the other missing ages.

```python
df.loc[df['age'] > 70, 'age'] = None
```

> **Why not keep it?** One wrong value can spoil a statistic. With the 380 in
> the data, the mean age is 40.7 years. Without it, the mean is 32.8.

### Salary

```python
print(df.loc[df['salary'] < 30000, ['id', 'first_name', 'last_name', 'salary']])
```

```
    id first_name last_name  salary
45  46     Harper     Adams    6900
```

All other salaries are between 65 000 and 100 000. A salary of 6 900 looks
like a missing zero (69 000). Salaries are important, so we do not guess.
We flag the row:

```python
df.loc[df['salary'] < 30000, 'needs_review'] = True
```

## Step 9: Fill missing values

Now we return to the missing values from Step 3. We have three choices for
each column:

- **drop** the rows (we lose data),
- **fill** them with a placeholder such as `"Unknown"`,
- **fill** them with a calculated value (for numbers).

### Names and city

We cannot calculate a name, so we use a placeholder:

```python
df['first_name'] = df['first_name'].fillna('Unknown')
df['last_name'] = df['last_name'].fillna('Unknown')
df['city'] = df['city'].fillna('Unknown')
```

### Age: a simple approach

Five ages are missing now: four from the file, and the 380 we removed. A common
choice is the **median**, the middle value. Unlike the mean, it is not pulled
up or down by extreme values.

```python
print(df['age'].median())
```

```
32.0
```

We could write `df['age'].fillna(df['age'].median())`. Every missing age would
become 32.

### Age: a better approach

People in different departments may have different typical ages. We can use
the median **of each department**:

```python
print(df.groupby('department')['age'].median())
```

```
department
Customer Support    29.0
Design              29.0
Engineering         34.5
Finance             37.0
HR                  30.0
Marketing           30.0
Sales               32.0
Name: age, dtype: float64
```

`transform('median')` calculates the median of the department for each row.
`fillna` then uses that value only where the age is missing:

```python
dept_median = df.groupby('department')['age'].transform('median')

df['age'] = df['age'].fillna(dept_median)

print(df.loc[df['id'].isin([2, 7, 12, 28, 45]), ['id', 'department', 'age']])
```

```
    id        department   age
1    2         Marketing  30.0
6    7             Sales  32.0
11  12  Customer Support  29.0
27  28  Customer Support  29.0
44  45             Sales  32.0
```

> **Why we cleaned `department` first:** before Step 5, `engineering` and
> `Engineering` were separate groups. The medians would have been wrong.
> **The order of cleaning steps matters.**

Ages are whole numbers. Now that nothing is missing, we can change the type
back to integers:

```python
df['age'] = df['age'].astype(int)
```

> **Remember:** filled values are estimates, not real data. In a real project,
> write down which values you filled and how.

## Step 10: Final checks

Let's check that the problems are gone:

```python
print(df.isna().sum().sum())     # total missing values
print(df['id'].is_unique)        # every id appears once
print(df.shape)
print(df[df['needs_review']][['id', 'first_name', 'last_name', 'email', 'salary']])
```

```
0
True
(48, 11)
    id first_name last_name             email  salary
39  40  Charlotte     Allen      callen@email   79000
45  46     Harper     Adams  hadams@email.com    6900
```

- No missing values.
- Every `id` is unique. We kept the original ids, so each row can still be
  traced back to the source file.
- 48 rows (two duplicates removed) and 11 columns (we added `needs_review`).
- Two rows are flagged for a person to check.

Run `df.info()` once more. `age` is now `int64` and `join_date` is
`datetime64`.

## Step 11: Save the clean data

Never overwrite the original file. Save the result as a new file:

```python
df.to_csv('data/employees2_clean.csv', index=False)
```

`index=False` stops Pandas from writing the row numbers as an extra column.

> **Tip:** keep the raw file unchanged. If you make a mistake while cleaning,
> you can always start again from the original.

## Step 12: The complete script

Here are all the steps together. Run it once, and you get the same clean file
every time.

```python
import pandas as pd


def fix_date(fields):
    # Join a date split by a comma: '2020-01', '15' -> '2020-01-15'
    return fields[:7] + [fields[7] + '-' + fields[8]] + fields[9:]


# Step 2: load, repairing the broken lines
df = pd.read_csv('data/employees2.csv', on_bad_lines=fix_date, engine='python')

# Step 4: remove duplicates (ignore the id column)
cols = df.columns.drop('id')
df = df.drop_duplicates(subset=cols, keep='first')

# Step 5: clean text columns
df['department'] = df['department'].str.strip().str.title()
df['department'] = df['department'].replace({'Hr': 'HR'})
df['city'] = df['city'].str.strip().str.title()
df['gender'] = df['gender'].replace({'male': 'Male', 'F': 'Female'})

# Step 6: clean emails and flag invalid ones
df['email'] = df['email'].str.strip().str.lower()
valid = df['email'].str.match(r'^[\w.]+@\w+\.[a-z]+$')
df['needs_review'] = ~valid

# Step 7: convert dates
df['join_date'] = pd.to_datetime(df['join_date'], format='%Y-%m-%d')

# Step 8: invalid values
df.loc[df['age'] > 70, 'age'] = None
df.loc[df['salary'] < 30000, 'needs_review'] = True

# Step 9: fill missing values
df['first_name'] = df['first_name'].fillna('Unknown')
df['last_name'] = df['last_name'].fillna('Unknown')
df['city'] = df['city'].fillna('Unknown')
dept_median = df.groupby('department')['age'].transform('median')
df['age'] = df['age'].fillna(dept_median).astype(int)

# Step 10: final checks
assert df.isna().sum().sum() == 0
assert df['id'].is_unique

# Step 11: save
df.to_csv('data/employees2_clean.csv', index=False)

print(df.head())
print(f'Rows: {len(df)}, flagged for review: {df["needs_review"].sum()}')
```

`assert` stops the script with an error if the condition is not true. It is a
simple way to make sure the cleaning really worked.

## Step 13 (optional): Data Wrangler in VS Code

**Data Wrangler** is a free VS Code extension. It shows your data in a table
and lets you clean it by clicking. Every operation also creates Pandas code
that you can copy.

1. Install the **Data Wrangler** extension from the Extensions view in VS Code.
2. Data Wrangler reads CSV files with Pandas, so opening `employees2.csv`
   directly fails on the broken lines from Step 2. Run the loading code from
   Step 2 in a Jupyter notebook first.
3. In the notebook, click **Open 'df' in Data Wrangler** under the cell output
   (or use the **Data Wrangler** button in the Variables view).
4. Click a column header to see a summary: missing values, distinct values,
   and a small chart. This is a fast way to spot problems like `ENGINEERING `.
5. Use the **Operations** panel on the left. Useful operations for this
   tutorial (exact names can differ slightly between versions):
   - **Drop duplicate rows**: select every column except `id` (Step 4)
   - **Strip whitespace** and **Capitalize first character**/**Convert text to
     lowercase** (Steps 5 and 6)
   - **Find and replace** (for `F` -> `Female`, `Hr` -> `HR`)
   - **Change column type** to `datetime64` (Step 7)
   - **Fill missing values** (Step 9)
6. When you are done, export the generated Python code to your notebook, or
   save the clean data as a new file. Both options are in the **Export** menu
   in the toolbar.

> **Tip:** compare the code Data Wrangler generates with the script in Step 12.
> Both do the same job. Writing the code yourself helps you understand each
> step.

## Exercises

1. Instead of fixing the bad lines, load the file with `on_bad_lines='skip'`.
   Which two employees are missing?
2. Find all employees who joined before 2018.
3. Fill the missing ages with the overall median instead of the department
   median. Which values change?
4. Add a new column `years_in_company` with the number of full years between
   `join_date` and today. Hint: `pd.Timestamp.today()` and `.dt.days`.
5. Write a check that flags salaries more than 50 % below the median salary of
   the employee's department.

## Quick summary

- **Look at the raw file first.** Many problems are visible right away.
- Repair broken CSV lines with `on_bad_lines` instead of losing them.
- Start with `df.info()` and `df.isna().sum()`.
- Duplicates may differ only in their id. Use `drop_duplicates(subset=...)`.
- Clean text with `str.strip()`, `str.lower()`, `str.title()`, and `replace`.
- Convert text dates with `pd.to_datetime(..., format=...)`.
- Check that numbers are realistic. A wrong value is worse than a missing one.
- Fill missing numbers with the median. Group medians are often more accurate.
- **The order of steps matters.** Clean categories before you group by them.
- Flag what you cannot fix, keep the original file, and check your result.
