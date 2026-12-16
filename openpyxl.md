# Openpyxl

Openpyxl is a Python library for reading and writing Excel files  
(`xlsx`, `xlsm`, `xltx` and `xltm`). With it, a Python script can do what  
we normally do by hand in Excel: fill in cells, read values, add formulas,  
format a table, create several sheets or draw a chart.  

In this chapter we go step by step. Every example is short and creates  
its own file, so you can run it and open the result in Excel or  
LibreOffice Calc.


## Why automate Excel?

Excel is everywhere. Colleagues send data in Excel, managers want  
reports in Excel. Doing the same thing by hand every week is slow and  
error-prone. With openpyxl we can, for example:

- generate a weekly sales report with formatting and a chart
- read values from dozens of files sent by different branches
- fill in a template (an invoice, a timesheet) with data from a database
- check a spreadsheet for missing or wrong values

> [!NOTE]
> If you only need to *analyse* data stored in Excel, Pandas is usually  
> faster to work with: `pd.read_excel` and `df.to_excel`. Pandas actually  
> uses openpyxl under the hood for `xlsx` files. We reach for openpyxl  
> directly when we care about the **workbook itself** — exact cells,  
> formatting, formulas, sheets and charts.


## The xlsx format

`xlsx` is the default file format of Microsoft Excel since 2007. It is  
based on the open *Office Open XML* standard; an `xlsx` file is in fact  
a zip archive of XML files. The `xlsm` variant can also contain macros.  

The older `xls` format is a closed binary format and openpyxl **cannot**  
read it. Open such a file in Excel and save it as `xlsx` first.


## Installation

```
pip install openpyxl
```


## Basic terms

Before writing code, let's name the parts of an Excel file. The names  
are the same in openpyxl.

- **workbook** — the whole file
- **worksheet** (sheet) — one tab in the workbook
- **cell** — one box in a sheet, addressed by a column letter and a row  
  number, for example `A1` or `C7`
- **active sheet** — the sheet that is selected when the file is opened

Rows are numbered from **1** and columns from **1** (column `A` is 1,  
`B` is 2 and so on). This is different from Python lists, which start  
at 0.


## Creating a new file

Our first program creates a workbook, writes three values and saves it.

```python
from openpyxl import Workbook
from datetime import date

book = Workbook()
sheet = book.active

sheet['A1'] = 56
sheet['A2'] = 43
sheet['A3'] = date.today()

book.save('sample.xlsx')
```

Let's go through it line by line.

```python
book = Workbook()
```

We create a new, empty workbook. It lives only in memory for now.

```python
sheet = book.active
```

A new workbook always has one sheet. We get it through the `active`  
attribute.

```python
sheet['A1'] = 56
sheet['A2'] = 43
sheet['A3'] = date.today()
```

We write values to cells. Openpyxl keeps Python types: numbers are  
stored as numbers and a `date` becomes a real Excel date, not just text.

```python
book.save('sample.xlsx')
```

Finally, we save the workbook to a file. Without `save`, nothing is  
written to the disk.

> [!WARNING]
> `save` overwrites an existing file without asking. Also, close the file  
> in Excel before running the script — on Windows, Excel locks open files  
> and the script fails with `PermissionError`.


## Writing to a cell

There are two ways to address a cell:

- by its name, like in Excel: `sheet['B2']`
- by row and column numbers with the `cell` method: `sheet.cell(row=2, column=2)`

```python
from openpyxl import Workbook

book = Workbook()
sheet = book.active

sheet['A1'] = 1
sheet.cell(row=2, column=2).value = 2
sheet.cell(row=3, column=3, value=3)

book.save('write2cell.xlsx')
```

All three lines do the same kind of work; the values end up diagonally  
in `A1`, `B2` and `C3`. The cell name is easier to read, while row and  
column numbers are handy inside loops, where we compute the position.

```python
from openpyxl import Workbook

book = Workbook()
sheet = book.active

# a multiplication table 1..9
for row in range(1, 10):
    for col in range(1, 10):
        sheet.cell(row=row, column=col, value=row * col)

book.save('multiplication.xlsx')
```

Two short loops fill 81 cells.


## Appending rows

Most data is a table — one record per row. The `append` method adds  
a whole row below the last used row of the sheet.

```python
from openpyxl import Workbook

book = Workbook()
sheet = book.active

sheet.append(['Name', 'Math', 'Physics', 'Chemistry'])

rows = [
    ['Anna', 88, 46, 57],
    ['Boris', 89, 38, 12],
    ['Cyril', 23, 59, 78],
    ['Dana', 56, 21, 98],
    ['Eva', 24, 18, 43],
    ['Filip', 34, 15, 67],
]

for row in rows:
    sheet.append(row)

book.save('students.xlsx')
```

The first `append` writes the header, each following one adds a student.  
We do not have to track row numbers ourselves.

![Students table](images/openpyxl-students.png)

The data can come from anywhere — a list, a CSV file or a database  
query. As long as each row is a list or a tuple, `append` accepts it.


## Reading a cell

Reading works the other way round: we load an existing workbook  
with `load_workbook` and ask for cell values. The following example  
reads the `sample.xlsx` file created earlier.

```python
import openpyxl

book = openpyxl.load_workbook('sample.xlsx')
sheet = book.active

a1 = sheet['A1']
a2 = sheet['A2']
a3 = sheet.cell(row=3, column=1)

print(a1.value)
print(a2.value)
print(a3.value)
```

```
56
43
2026-12-16 00:00:00
```

Note that `sheet['A1']` returns a **cell object**, not the value.  
The value itself is in the `value` attribute. An empty cell has the  
value `None`.  

The date is read back as a Python `datetime` object. The exact  
date in the output depends on when you created the file.


## Reading a range of cells

Like in Excel, we can select a rectangle of cells with a range such as  
`A1:D3`. We get back rows, and each row holds its cells.

```python
import openpyxl

book = openpyxl.load_workbook('students.xlsx')
sheet = book.active

for row in sheet['A1:D3']:
    for cell in row:
        print(cell.value, end=' ')
    print()
```

```
Name Math Physics Chemistry 
Anna 88 46 57 
Boris 89 38 12 
```

Whole columns and rows work too: `sheet['B']` is column B and  
`sheet[2]` is the second row.

```python
import openpyxl

book = openpyxl.load_workbook('students.xlsx')
sheet = book.active

for cell in sheet['A']:
    print(cell.value)
```

```
Name
Anna
Boris
Cyril
Dana
Eva
Filip
```


## Iterating over rows

For larger tables, the `iter_rows` method is the usual tool. Its handy  
parameter `values_only=True` gives us plain values instead of cell  
objects, so we do not have to write `.value` everywhere.

```python
import openpyxl

book = openpyxl.load_workbook('students.xlsx')
sheet = book.active

for row in sheet.iter_rows(min_row=2, values_only=True):
    print(row)
```

```
('Anna', 88, 46, 57)
('Boris', 89, 38, 12)
('Cyril', 23, 59, 78)
('Dana', 56, 21, 98)
('Eva', 24, 18, 43)
('Filip', 34, 15, 67)
```

`min_row=2` skips the header. Each row comes as a tuple, so we can  
unpack it into named variables and do something useful:

```python
import openpyxl

book = openpyxl.load_workbook('students.xlsx')
sheet = book.active

for name, math, physics, chemistry in sheet.iter_rows(min_row=2, values_only=True):
    average = (math + physics + chemistry) / 3
    print(f'{name:6} {average:5.1f}')
```

```
Anna    63.7
Boris   46.3
Cyril   53.3
Dana    58.3
Eva     28.3
Filip   38.7
```

Besides `min_row`, the method also accepts `max_row`, `min_col` and  
`max_col` to read only part of the sheet.


## Iterating over columns

The `iter_cols` method walks the sheet column by column. This is  
convenient when each column is one variable, like a school subject.

```python
import openpyxl
import statistics

book = openpyxl.load_workbook('students.xlsx')
sheet = book.active

for column in sheet.iter_cols(min_col=2, values_only=True):
    subject = column[0]
    scores = column[1:]
    print(f'{subject:10} average: {statistics.mean(scores):.1f}')
```

```
Math       average: 52.3
Physics    average: 32.8
Chemistry  average: 59.2
```

The first value of each column is the header, the rest are the scores.


## Formulas

A cell can hold an Excel formula. We write it as a string that starts  
with `=`, exactly as we would type it into Excel.

```python
from openpyxl import Workbook

book = Workbook()
sheet = book.active

sheet.append(['Item', 'Price', 'Quantity', 'Total'])

items = [
    ['Pen', 1.20, 10],
    ['Notebook', 2.50, 4],
    ['Folder', 0.80, 25],
    ['Stapler', 6.90, 1],
]

for item in items:
    sheet.append(item)

# a formula in every row: price * quantity
for row in range(2, 6):
    sheet[f'D{row}'] = f'=B{row}*C{row}'

sheet['C6'] = 'Sum'
sheet['D6'] = '=SUM(D2:D5)'

book.save('formulas.xlsx')
```

Openpyxl only **stores** the formula; it does not calculate it. The result  
is computed by Excel or LibreOffice when the file is opened.

This has one consequence when reading. By default, `load_workbook`  
returns the formula text. With `data_only=True`, it returns the value  
that was calculated the last time the file was **saved in Excel**.

```python
import openpyxl

book = openpyxl.load_workbook('formulas.xlsx')
print(book.active['D6'].value)

book = openpyxl.load_workbook('formulas.xlsx', data_only=True)
print(book.active['D6'].value)
```

```
=SUM(D2:D5)
None
```

We get `None` because our file was created by Python and no spreadsheet  
application has calculated it yet. Open it in Excel, save it, and run  
the script again — now you get `48.9`.


## Styling cells

A plain table works, but a report should look good. Openpyxl can set  
fonts, colours, alignment, column widths and number formats. Let's  
improve the shopping list from the previous section.

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

book = Workbook()
sheet = book.active
sheet.title = 'Order'

sheet.append(['Item', 'Price', 'Quantity', 'Total'])

items = [
    ['Pen', 1.20, 10],
    ['Notebook', 2.50, 4],
    ['Folder', 0.80, 25],
    ['Stapler', 6.90, 1],
]

for item in items:
    sheet.append(item)

for row in range(2, 6):
    sheet[f'D{row}'] = f'=B{row}*C{row}'

sheet['C6'] = 'Sum'
sheet['D6'] = '=SUM(D2:D5)'

# header: bold white text on a blue background, centered
for cell in sheet[1]:
    cell.font = Font(bold=True, color='FFFFFF')
    cell.fill = PatternFill('solid', fgColor='4472C4')
    cell.alignment = Alignment(horizontal='center')

# money columns with two decimal places and the euro sign
for row in range(2, 7):
    sheet[f'B{row}'].number_format = '#,##0.00 €'
    sheet[f'D{row}'].number_format = '#,##0.00 €'

# the sum row in bold
sheet['C6'].font = Font(bold=True)
sheet['D6'].font = Font(bold=True)

# wider columns
sheet.column_dimensions['A'].width = 14
sheet.column_dimensions['B'].width = 12
sheet.column_dimensions['D'].width = 12

book.save('order.xlsx')
```

The styles live in the `openpyxl.styles` module:

- `Font` — bold, italic, size, colour
- `PatternFill` — background colour; colours are given in hex,  
  like in HTML (`4472C4` is a shade of blue)
- `Alignment` — horizontal and vertical alignment, text wrapping
- `number_format` — how a number is displayed; the stored value stays  
  the same

![Styled order with formulas](images/openpyxl-order.png)


## Statistics from a sheet

A common task: a sheet full of numbers, and we want a quick summary.  
First, let's create such a file — 25 rows and 10 columns of random  
numbers.

```python
import random
from openpyxl import Workbook

book = Workbook()
sheet = book.active

for _ in range(25):
    sheet.append([random.randint(1, 100) for _ in range(10)])

book.save('numbers.xlsx')
```

Now we read all values into one list and use the `statistics` module  
from the standard library.

```python
import openpyxl
import statistics as stats

book = openpyxl.load_workbook('numbers.xlsx')
sheet = book.active

values = []

for row in sheet.iter_rows(values_only=True):
    values.extend(row)

print(f'Number of values: {len(values)}')
print(f'Sum of values: {sum(values)}')
print(f'Minimum value: {min(values)}')
print(f'Maximum value: {max(values)}')
print(f'Mean: {stats.mean(values)}')
print(f'Median: {stats.median(values)}')
print(f'Standard deviation: {stats.stdev(values):.2f}')
print(f'Variance: {stats.variance(values):.2f}')
```

The numbers are random, so your output will differ. The `extend`  
method adds all values of a row to the list at once.


## Which cells contain data?

Before reading a sheet we often do not know how big it is. The sheet  
can tell us: `dimensions` gives the range of used cells, and `max_row`  
and `max_column` give the last used row and column.

```python
from openpyxl import Workbook

book = Workbook()
sheet = book.active

sheet['A3'] = 39
sheet['B3'] = 19

rows = [
    (88, 46),
    (89, 38),
    (23, 59),
    (56, 21),
    (24, 18),
    (34, 15),
]

for row in rows:
    sheet.append(row)

print(sheet.dimensions)
print('Minimum row:', sheet.min_row)
print('Maximum row:', sheet.max_row)
print('Minimum column:', sheet.min_column)
print('Maximum column:', sheet.max_column)

for c1, c2 in sheet[sheet.dimensions]:
    print(c1.value, c2.value)

book.save('dimensions.xlsx')
```

```
A3:B9
Minimum row: 3
Maximum row: 9
Minimum column: 1
Maximum column: 2
39 19
88 46
89 38
23 59
56 21
24 18
34 15
```

The data starts in row 3, because that is the first cell we wrote to.  
`append` then continued below the last used row.


## Working with sheets

A workbook can have many sheets. Let's create a workbook with one sheet  
per month.

```python
from openpyxl import Workbook

book = Workbook()

sheet = book.active
sheet.title = 'January'

book.create_sheet('February')
book.create_sheet('March')

book['March']['A1'] = 'Sales in March'

book.save('sheets.xlsx')
```

- `title` renames a sheet
- `create_sheet` adds a new sheet at the end
- `book['March']` gets a sheet by its name

Now let's read the file and look at its sheets.

```python
import openpyxl

book = openpyxl.load_workbook('sheets.xlsx')

print(book.sheetnames)

sheet = book['March']
print(sheet.title)
print(sheet['A1'].value)

for sheet in book:
    print(sheet.title, sheet.max_row)
```

```
['January', 'February', 'March']
March
Sales in March
January 1
February 1
March 1
```

The `sheetnames` attribute is a list of sheet names. Looping over the  
workbook goes through all of its sheets — useful when every sheet has  
the same layout, like one per month.

> [!NOTE]
> Older tutorials use `get_sheet_names()` and `get_sheet_by_name()`.  
> These methods are deprecated — they still work but print a warning  
> and may disappear in a future version. Use `sheetnames` and  
> `book['name']` instead.


## Filtering and sorting

A sheet has an `auto_filter` attribute, which adds the filter buttons to  
the header row, the same as *Data → Filter* in Excel.

```python
from openpyxl import Workbook

book = Workbook()
sheet = book.active

data = [
    ['Item', 'Colour'],
    ['pen', 'brown'],
    ['book', 'black'],
    ['plate', 'white'],
    ['chair', 'brown'],
    ['coin', 'gold'],
    ['bed', 'brown'],
    ['notebook', 'white'],
]

for row in data:
    sheet.append(row)

sheet.auto_filter.ref = 'A1:B8'
sheet.auto_filter.add_filter_column(1, ['brown', 'white'])
sheet.auto_filter.add_sort_condition('B2:B8')

book.save('filtered.xlsx')
```

- `ref` sets the range with the filter buttons
- `add_filter_column(1, ...)` keeps only brown and white items in the  
  second column (columns are counted from 0 here)
- `add_sort_condition` sorts by colour

Openpyxl only **saves the conditions**, it does not hide or reorder any  
rows itself. The spreadsheet application applies them; in Excel, you may  
need to click *Data → Reapply*.

If you need the filtered data in Python, filter it in Python:

```python
import openpyxl

book = openpyxl.load_workbook('filtered.xlsx')
sheet = book.active

for item, colour in sheet.iter_rows(min_row=2, values_only=True):
    if colour in ('brown', 'white'):
        print(item, colour)
```


## Charts

Openpyxl can create native Excel charts: bar, line, area, pie, scatter,  
bubble and others. The chart stays linked to the cells — change a number  
in Excel and the chart updates.  

Creating a chart takes three steps:

1. write the data to the sheet
2. tell the chart where the data and the labels are, using `Reference`
3. place the chart on the sheet with `add_chart`

```python
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference

book = Workbook()
sheet = book.active

rows = [
    ['Month', 'Sales'],
    ['January', 1200],
    ['February', 1450],
    ['March', 1100],
    ['April', 1800],
    ['May', 2100],
    ['June', 1950],
]

for row in rows:
    sheet.append(row)

# the numbers, including the header in B1 (used as the series name)
data = Reference(sheet, min_col=2, min_row=1, max_row=7)

# the labels below the bars
months = Reference(sheet, min_col=1, min_row=2, max_row=7)

chart = BarChart()
chart.title = 'Sales in the first half of the year'
chart.y_axis.title = 'Sales (€)'
chart.x_axis.title = 'Month'
chart.legend = None

chart.add_data(data, titles_from_data=True)
chart.set_categories(months)

sheet.add_chart(chart, 'D2')

book.save('bar_chart.xlsx')
```

A `Reference` describes a block of cells by its first and last row and  
column. With `titles_from_data=True`, the first cell of the data  
(`B1`, *Sales*) becomes the name of the series instead of a value.  
The chart's top-left corner is placed at cell `D2`.

![Bar chart](images/openpyxl-bar-chart.png)

To get a different chart type, import and use `LineChart` or `PieChart`  
instead of `BarChart`; the rest of the code stays the same.

> [!WARNING]
> Openpyxl does not understand every feature of Excel. When we load and  
> save an existing file, some content — for example shapes, form  
> controls or macros in `xlsx` files — can be lost. Work on a copy  
> of important files.


## Openpyxl and Pandas

In data analysis, the two libraries work well together. Pandas does the  
calculations, openpyxl (used by Pandas behind the scenes) writes the  
file, and then we can open the file with openpyxl and polish it.

```python
import pandas as pd
import openpyxl
from openpyxl.styles import Font

df = pd.read_excel('students.xlsx')
df['Average'] = df[['Math', 'Physics', 'Chemistry']].mean(axis=1).round(1)

print(df)

df.to_excel('students_report.xlsx', index=False)

# polish the result with openpyxl
book = openpyxl.load_workbook('students_report.xlsx')
sheet = book.active

for cell in sheet[1]:
    cell.font = Font(bold=True)

book.save('students_report.xlsx')
```

```
    Name  Math  Physics  Chemistry  Average
0   Anna    88       46         57     63.7
1  Boris    89       38         12     46.3
2  Cyril    23       59         78     53.3
3   Dana    56       21         98     58.3
4    Eva    24       18         43     28.3
5  Filip    34       15         67     38.7
```


## Summary

- `Workbook()` creates a new file, `load_workbook()` opens an existing one,  
  `save()` writes it to disk
- cells are addressed as `sheet['B2']` or `sheet.cell(row=2, column=2)`;  
  rows and columns start at 1
- `append` adds a whole row at the bottom of the sheet
- `iter_rows(values_only=True)` is the easiest way to read a table
- formulas are strings starting with `=`; openpyxl stores them but does  
  not calculate them
- the `openpyxl.styles` module formats fonts, colours and numbers
- `create_sheet`, `sheetnames` and `book['name']` work with sheets
- `Reference` and `add_chart` create native Excel charts
