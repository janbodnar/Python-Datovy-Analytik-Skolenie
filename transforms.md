# Data transformations step by step

Data comes in many formats. A colleague sends you an Excel file, a web service
returns JSON, an old system exports XML, and your database speaks SQL. A data
analyst often has to **move data from one format into another**. We call this a
**data transformation** (or a data conversion).

In this tutorial we take one small dataset and convert it into many formats:

1. Prepare the environment
2. The dataset
3. Read a CSV file
4. CSV to Excel (XLSX)
5. CSV to JSON
6. JSON to CSV
7. What is XML?
8. Read an XML file
9. XML to CSV
10. XML to JSON
11. CSV to XML
12. CSV to HTML
13. CSV and SQLite database
14. JSON from a web application
15. Fetch JSON from a web application and save it as CSV
16. Show CSV data in the console
17. Optional: generate your own test data
18. Summary and exercises

The picture shows the idea. CSV is in the middle, and we move data to and from
the other formats:

```
  JSON  <------>  CSV  <------>  XML
                   |
     +---------+---+-----+-----------+
     |         |         |           |
     v         v         v           v
   XLSX      HTML     SQLite      console
                   (both ways)
```

JSON also comes from a web application (Steps 14 and 15).

> **Tip:** Every section is independent. Read one section, run its script,
> look at the result, and only then move on.

## Step 1: Prepare the environment

### Where to run the scripts

All scripts in this tutorial are run from the **root folder of this
repository** — the folder that contains `transforms.md` and the `data` folder.

- Scripts **read** input files from the `data` folder, for example
  `data/users.csv`.
- Scripts **write** output files into the current folder, for example
  `users.xlsx`. This way we never overwrite the original data.

Save each script into a file, for example `csv2xlsx.py`, and run it:

```
$ python csv2xlsx.py
```

### Install the packages

Some modules are part of Python itself (the *standard library*). Others we have
to install with `pip`.

| Module | Used for | Install? |
|---|---|---|
| `csv` | CSV files | built in |
| `json` | JSON files | built in |
| `xml.etree.ElementTree` | XML files | built in |
| `sqlite3` | SQLite database | built in |
| `openpyxl` | Excel files | `pip install openpyxl` |
| `jinja2` | HTML templates | `pip install jinja2` |
| `flask` | web application | `pip install flask` |
| `httpx` | HTTP requests | `pip install httpx` |
| `rich` | nice console tables | `pip install rich` |
| `faker` | fake test data | `pip install faker` |

Install all of them with one command:

```
$ pip install openpyxl jinja2 flask httpx rich faker
```

## Step 2: The dataset

We work with three files in the `data` folder. They contain **the same five
users**, only in different formats:

- `data/users.csv`
- `data/users.json`
- `data/users.xml`

This is `data/users.csv`:

```
id,first_name,last_name,occupation,salary
1,Robert,Brown,programmer,5200
2,Pamela,Kyle,writer,4100
3,Lucy,Smith,teacher,3900
4,John,Doe,doctor,6100
5,Alice,Johnson,engineer,5500
```

| Column | Meaning |
|---|---|
| `id` | user number |
| `first_name` | first name |
| `last_name` | last name |
| `occupation` | job |
| `salary` | monthly salary in euros |

A small file is good for learning: you can check every result with your own
eyes. When the code works, it works the same for a file with a million rows.

## Step 3: Read a CSV file

**CSV** stands for *comma-separated values*. It is a plain text file. Each line
is one row, and commas separate the values. The first line usually holds the
column names — we call it the **header**.

Python has a built-in `csv` module. It knows how to split lines correctly, even
when a value itself contains a comma (such values are put in quotes).

### Rows as lists: `csv.reader`

```python
import csv

with open('data/users.csv', newline='') as f:
    reader = csv.reader(f)

    for row in reader:
        print(row)
```

Let's go through the code line by line.

- `import csv` — loads the `csv` module.
- `with open(...) as f:` — opens the file. The `with` block closes the file
  automatically when the block ends.
- `newline=''` — the `csv` module wants to handle line endings itself. Always
  add this option when you open a CSV file.
- `csv.reader(f)` — creates a reader. A reader gives us the file row by row.
- `for row in reader:` — every `row` is a **list** of values.

Output:

```
['id', 'first_name', 'last_name', 'occupation', 'salary']
['1', 'Robert', 'Brown', 'programmer', '5200']
['2', 'Pamela', 'Kyle', 'writer', '4100']
['3', 'Lucy', 'Smith', 'teacher', '3900']
['4', 'John', 'Doe', 'doctor', '6100']
['5', 'Alice', 'Johnson', 'engineer', '5500']
```

The header is just the first row. To get the salary of Robert, we would have to
remember that salary is at position 4: `row[4]`. That is easy to get wrong.

### Rows as dictionaries: `csv.DictReader`

`csv.DictReader` reads the header for us and uses the column names as keys.

```python
import csv

with open('data/users.csv', newline='') as f:
    reader = csv.DictReader(f)

    for row in reader:
        print(row)
```

Output:

```
{'id': '1', 'first_name': 'Robert', 'last_name': 'Brown', 'occupation': 'programmer', 'salary': '5200'}
{'id': '2', 'first_name': 'Pamela', 'last_name': 'Kyle', 'occupation': 'writer', 'salary': '4100'}
{'id': '3', 'first_name': 'Lucy', 'last_name': 'Smith', 'occupation': 'teacher', 'salary': '3900'}
{'id': '4', 'first_name': 'John', 'last_name': 'Doe', 'occupation': 'doctor', 'salary': '6100'}
{'id': '5', 'first_name': 'Alice', 'last_name': 'Johnson', 'occupation': 'engineer', 'salary': '5500'}
```

Now every row is a **dictionary**, and we can write `row['salary']` instead of
`row[4]`. The header is not printed as a row — `DictReader` used it for the
keys.

### Everything is text

Look closely at the output: `'5200'` is in quotes. A CSV file is plain text,
so **every value we read is a string**. Python cannot add `100` to the string
`'5200'`. When we need numbers, we must convert them with `int()` or `float()`.

The next script reads the file in a function, converts the numbers, and
**returns** the list of users.

```python
import csv


def read_users(filename):
    users = []

    with open(filename, newline='') as f:
        reader = csv.DictReader(f)

        for row in reader:
            row['id'] = int(row['id'])
            row['salary'] = int(row['salary'])
            users.append(row)

    return users


users = read_users('data/users.csv')

print(users[0])
print(users[0]['salary'] + 100)
```

- `users = []` — we start with an empty list.
- `row['salary'] = int(row['salary'])` — replaces the text `'5200'` with the
  number `5200`.
- `users.append(row)` — adds the row to the list.
- `return users` — the function gives the finished list back to the caller.

Output:

```
{'id': 1, 'first_name': 'Robert', 'last_name': 'Brown', 'occupation': 'programmer', 'salary': 5200}
5300
```

Now `id` and `salary` are numbers (no quotes), and we can calculate with them.

## Step 4: CSV to Excel (XLSX)

Many people in a company work in Excel. With the `openpyxl` module we can
create real `.xlsx` files.

```python
import csv
from openpyxl import Workbook
from openpyxl.styles import Font

book = Workbook()
sheet = book.active
sheet.title = 'Users'

with open('data/users.csv', newline='') as f:
    reader = csv.reader(f)

    header = next(reader)
    sheet.append(header)

    for row in reader:
        _id, first_name, last_name, occupation, salary = row
        sheet.append([int(_id), first_name, last_name, occupation, int(salary)])

for cell in sheet[1]:
    cell.font = Font(bold=True)

sheet.column_dimensions['B'].width = 15
sheet.column_dimensions['C'].width = 15
sheet.column_dimensions['D'].width = 15

book.save('users.xlsx')
print('users.xlsx created')
```

Step by step:

- `Workbook()` — creates a new, empty Excel file in memory.
- `book.active` — the first sheet of the workbook. We rename it to `Users`.
- `header = next(reader)` — `next()` takes **one** row from the reader. This is
  the header. The `for` loop then continues with the second row.
- `sheet.append(...)` — writes a list of values as a new row at the bottom of
  the sheet.
- `_id, first_name, ... = row` — *unpacking*: the five values of the list go
  into five variables. We use `_id` because `id` is the name of a built-in
  Python function.
- `int(_id)`, `int(salary)` — we convert numbers, so Excel stores them as
  numbers, not as text. Then you can use `SUM` or sort by salary in Excel.
- `sheet[1]` — the first row of the sheet. We make its cells bold.
- `column_dimensions['B'].width = 15` — makes column B wider, so the names fit.
- `book.save('users.xlsx')` — writes the workbook to the disk.

Open `users.xlsx` in Excel or LibreOffice Calc and check the result.

> **Note:** Excel counts rows from 1, not from 0 like Python lists.

## Step 5: CSV to JSON

**JSON** (*JavaScript Object Notation*) is the most common format on the web.
It looks very much like Python dictionaries and lists. Web services (APIs)
usually send and receive JSON.

Python has a built-in `json` module.

```python
import csv
import json

users = []

with open('data/users.csv', newline='') as f:
    reader = csv.DictReader(f)

    for row in reader:
        row['id'] = int(row['id'])
        row['salary'] = int(row['salary'])
        users.append(row)

data = {'users': users}

with open('users.json', 'w') as f:
    json.dump(data, f, indent=2)

print('users.json created')
```

- We read the users as dictionaries and convert the numbers, like in Step 3.
- `data = {'users': users}` — we put the list inside a dictionary under the key
  `users`. This is the same structure as in `data/users.json`. It is a common
  habit: the file says what it contains.
- `open('users.json', 'w')` — `'w'` means *write*. If the file exists, it is
  overwritten.
- `json.dump(data, f, indent=2)` — converts the Python data into JSON text and
  writes it into the file. `indent=2` makes the output readable for people.
  Without it, everything would be on one long line.

The start of `users.json`:

```json
{
  "users": [
    {
      "id": 1,
      "first_name": "Robert",
      "last_name": "Brown",
      "occupation": "programmer",
      "salary": 5200
    },
    ...
```

See the difference: `"Robert"` has quotes because it is text, `5200` has no
quotes because it is a number. If we forgot `int()`, the salary would be stored
as the text `"5200"`.

| Python | JSON |
|---|---|
| `dict` | object `{ }` |
| `list` | array `[ ]` |
| `str` | string `"..."` |
| `int`, `float` | number |
| `True`, `False` | `true`, `false` |
| `None` | `null` |

## Step 6: JSON to CSV

Now the opposite direction. We read `data/users.json` and write a CSV file.

```python
import csv
import json

with open('data/users.json') as f:
    data = json.load(f)

users = data['users']

with open('users_from_json.csv', 'w', newline='') as f:
    fieldnames = ['id', 'first_name', 'last_name', 'occupation', 'salary']
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(users)

print('users_from_json.csv created')
```

- `json.load(f)` — reads the JSON file and turns it into Python data: a
  dictionary with one key, `users`.
- `data['users']` — the list of user dictionaries.
- `csv.DictWriter` — the partner of `DictReader`. It writes dictionaries as
  CSV rows.
- `fieldnames` — the columns and their order in the CSV file.
- `writer.writeheader()` — writes the header line.
- `writer.writerows(users)` — writes all rows at once. Each dictionary becomes
  one line.

> **Note:** `json.load` reads from a **file**, `json.loads` (with *s* for
> *string*) reads from a **string**. The same pair exists for writing:
> `json.dump` and `json.dumps`.

## Step 7: What is XML?

**XML** (*eXtensible Markup Language*) is an older format than JSON, but it is
still everywhere: in banks, in government systems, in office documents, in
RSS feeds, and in many company systems.

This is the beginning of `data/users.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<users>
  <user>
    <id>1</id>
    <first_name>Robert</first_name>
    <last_name>Brown</last_name>
    <occupation>programmer</occupation>
    <salary>5200</salary>
  </user>
  <user>
    <id>2</id>
    ...
  </user>
</users>
```

The important terms:

- **Element** — a piece of data between a start tag and an end tag, for
  example `<salary>5200</salary>`. The tag name is `salary`.
- **Text** — the value inside an element: `5200`.
- **Nesting** — elements can contain other elements. Every `<user>` contains
  five elements.
- **Root element** — the one element that contains everything else. Here it is
  `<users>`. An XML file has exactly one root.
- The first line, `<?xml ... ?>`, is the **XML declaration**. It says which
  version and which text encoding the file uses.

We can draw the file as a tree:

```
users
├── user
│   ├── id          1
│   ├── first_name  Robert
│   ├── last_name   Brown
│   ├── occupation  programmer
│   └── salary      5200
├── user
│   └── ...
└── ...
```

XML compared with what we already know:

| CSV | JSON | XML |
|---|---|---|
| one line = one row | one object `{ }` = one row | one `<user>` element = one row |
| column in the header | key `"salary"` | tag `<salary>` |
| all values are text | text, numbers, true/false | all values are text |

> **Important:** In XML, like in CSV, every value is text. We must convert
> numbers ourselves.

## Step 8: Read an XML file

Python has a built-in module for XML: `xml.etree.ElementTree`. The name is long,
so we import it under the short name `ET`. This is a very common convention.

```python
import xml.etree.ElementTree as ET

tree = ET.parse('data/users.xml')
root = tree.getroot()

print(root.tag)

for user in root.findall('user'):
    first_name = user.findtext('first_name')
    occupation = user.findtext('occupation')
    salary = int(user.findtext('salary'))

    print(first_name, occupation, salary)
```

Step by step:

- `ET.parse('data/users.xml')` — reads the whole file and builds the tree in
  memory.
- `tree.getroot()` — gives us the root element, `<users>`.
- `root.tag` — the name of the element. It prints `users`.
- `root.findall('user')` — finds all `<user>` elements **directly inside** the
  root. It returns a list, so we can loop over it.
- `user.findtext('first_name')` — finds the `<first_name>` element inside this
  user and returns its text. If the element is missing, it returns `None`.
- `int(...)` — the salary is text, so we convert it.

Output:

```
users
Robert programmer 5200
Pamela writer 4100
Lucy teacher 3900
John doctor 6100
Alice engineer 5500
```

> **Security note:** `ElementTree` is fine for files you trust, such as files
> from your own company. For XML from unknown sources on the internet, the
> Python documentation recommends the `defusedxml` package, which protects
> against specially crafted malicious files.

## Step 9: XML to CSV

Now we connect what we know: read users from XML and write them with
`csv.DictWriter`.

```python
import csv
import xml.etree.ElementTree as ET

fieldnames = ['id', 'first_name', 'last_name', 'occupation', 'salary']

tree = ET.parse('data/users.xml')
root = tree.getroot()

with open('users_from_xml.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()

    for user in root.findall('user'):
        row = {}

        for name in fieldnames:
            row[name] = user.findtext(name)

        writer.writerow(row)

print('users_from_xml.csv created')
```

- `fieldnames` — the list of columns. We use it twice: for the CSV header and
  for the tag names we look for in XML. The column names and the tag names are
  the same, so one list is enough.
- `row = {}` — an empty dictionary for one user.
- `for name in fieldnames:` — for each column, we find the XML element with the
  same name and store its text.
- `writer.writerow(row)` — writes one row. (`writerows` with *s* writes many
  rows; `writerow` writes one.)

We do not need `int()` here. CSV is text anyway, so the text from XML goes
straight into the file.

The result `users_from_xml.csv` is exactly the same as `data/users.csv`.

## Step 10: XML to JSON

For JSON the numbers matter, so this time we convert them.

```python
import json
import xml.etree.ElementTree as ET

tree = ET.parse('data/users.xml')
root = tree.getroot()

users = []

for user in root.findall('user'):
    users.append({
        'id': int(user.findtext('id')),
        'first_name': user.findtext('first_name'),
        'last_name': user.findtext('last_name'),
        'occupation': user.findtext('occupation'),
        'salary': int(user.findtext('salary')),
    })

with open('users_from_xml.json', 'w') as f:
    json.dump({'users': users}, f, indent=2)

print('users_from_xml.json created')
```

- For every `<user>` we build one dictionary and add it to the list.
- `id` and `salary` are converted with `int()`, the other values stay text.
- We write the same structure as in Step 5: `{'users': [...]}`.

The result contains the same data as `data/users.json`.

## Step 11: CSV to XML

Writing XML is the opposite of reading: we **build** the tree element by
element, and then save it.

```python
import csv
import xml.etree.ElementTree as ET

root = ET.Element('users')

with open('data/users.csv', newline='') as f:
    reader = csv.DictReader(f)

    for row in reader:
        user = ET.SubElement(root, 'user')

        for name, value in row.items():
            child = ET.SubElement(user, name)
            child.text = value

tree = ET.ElementTree(root)
ET.indent(tree, space='  ')
tree.write('users_from_csv.xml', encoding='utf-8', xml_declaration=True)

print('users_from_csv.xml created')
```

Step by step:

- `ET.Element('users')` — creates the root element `<users>`.
- `ET.SubElement(root, 'user')` — creates a new `<user>` element **inside**
  the root.
- `row.items()` — gives pairs of (key, value), for example
  `('first_name', 'Robert')`.
- `ET.SubElement(user, name)` — creates an element like `<first_name>` inside
  the user.
- `child.text = value` — puts the text inside the element. The text must be a
  string; luckily, `DictReader` already gives us strings.
- `ET.ElementTree(root)` — wraps the root into a tree, which can be saved.
- `ET.indent(tree, space='  ')` — adds line breaks and spaces so that people
  can read the file. Without it, the whole XML would be on a single line.
  (This function exists since Python 3.9.)
- `tree.write(...)` — saves the file. `xml_declaration=True` adds the
  `<?xml ... ?>` line at the top.

The start of `users_from_csv.xml`:

```xml
<?xml version='1.0' encoding='utf-8'?>
<users>
  <user>
    <id>1</id>
    <first_name>Robert</first_name>
    <last_name>Brown</last_name>
    <occupation>programmer</occupation>
    <salary>5200</salary>
  </user>
  ...
```

## Step 12: CSV to HTML

To show data in a web browser, we need **HTML**. We could build HTML with
string concatenation, but that quickly becomes messy. A better tool is a
**template**: an HTML file with placeholders. The `jinja2` module fills the
placeholders with our data.

### The template

Create a folder named `templates` in the root folder of the repository, and
save this file into it as `templates/users.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Users</title>
    <style>
        table { border-collapse: collapse; }
        th, td { border: 1px solid #999; padding: 4px 10px; }
        th { background-color: #eee; }
    </style>
</head>
<body>

    <h2>Users</h2>

    <table>
        <thead>
        <tr>
            <th>Id</th>
            <th>First name</th>
            <th>Last name</th>
            <th>Occupation</th>
            <th>Salary</th>
        </tr>
        </thead>

        <tbody>
        {% for user in users %}
        <tr>
            <td>{{ user.id }}</td>
            <td>{{ user.first_name }}</td>
            <td>{{ user.last_name }}</td>
            <td>{{ user.occupation }}</td>
            <td>{{ user.salary }}</td>
        </tr>
        {% endfor %}
        </tbody>
    </table>

    <p>Number of users: {{ users | length }}</p>

</body>
</html>
```

Most of the file is ordinary HTML. Jinja adds two kinds of special marks:

- `{% ... %}` — a **statement**, for example a loop. `{% for user in users %}`
  repeats everything until `{% endfor %}` once for every user. So the table
  gets one `<tr>` row for every user.
- `{{ ... }}` — an **expression**. Jinja replaces it with a value.
  `{{ user.first_name }}` becomes `Robert`.
- `{{ users | length }}` — the `|` sign applies a **filter**. The `length`
  filter returns the number of items, here `5`.

### The script

```python
import csv
from jinja2 import Environment, FileSystemLoader

with open('data/users.csv', newline='') as f:
    reader = csv.DictReader(f)
    users = list(reader)

env = Environment(loader=FileSystemLoader('templates'))
template = env.get_template('users.html')

html = template.render(users=users)

with open('users.html', 'w') as f:
    f.write(html)

print('users.html created')
```

- `users = list(reader)` — a short way to read all rows into a list of
  dictionaries. We only display the values, so we do not need to convert
  numbers.
- `FileSystemLoader('templates')` — tells Jinja to look for templates in the
  `templates` folder.
- `env.get_template('users.html')` — loads our template.
- `template.render(users=users)` — fills the template. The name on the left,
  `users`, is the name used inside the template (`{% for user in users %}`).
  The result is a normal string with finished HTML.
- We write the string into `users.html` in the current folder.

Open `users.html` in your web browser. You see a table with five users.

## Step 13: CSV and SQLite database

**SQLite** is a small database stored in a single file. It is built into
Python, so we need nothing extra. A database is useful when the data gets big,
or when we want to ask questions with SQL.

### Load CSV into the database

```python
import csv
import sqlite3

rows = []

with open('data/users.csv', newline='') as f:
    reader = csv.DictReader(f)

    for row in reader:
        rows.append((int(row['id']), row['first_name'], row['last_name'],
                     row['occupation'], int(row['salary'])))

con = sqlite3.connect('users.db')
cur = con.cursor()

cur.execute('DROP TABLE IF EXISTS users')
cur.execute('''CREATE TABLE users(
    id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    occupation TEXT,
    salary INTEGER
)''')

cur.executemany('INSERT INTO users VALUES(?, ?, ?, ?, ?)', rows)
con.commit()

print(cur.rowcount, 'rows inserted')

con.close()
```

Step by step:

- `rows.append((...))` — this time each row is a **tuple** (values in round
  brackets). The order of values must match the order of the table columns.
- `sqlite3.connect('users.db')` — opens the database file. If it does not
  exist, SQLite creates it.
- `con.cursor()` — a cursor is the object we use to run SQL commands.
- `DROP TABLE IF EXISTS users` — deletes the old table, so we can run the
  script again and again without errors.
- `CREATE TABLE users(...)` — creates the table. Each column has a type:
  `INTEGER` for whole numbers, `TEXT` for text.
- `executemany(...)` — runs the `INSERT` command once for every tuple in
  `rows`.
- `?` — **placeholders**. SQLite puts the values into them safely. Never build
  SQL by gluing strings together with values; placeholders protect you from
  errors and from SQL injection.
- `con.commit()` — saves the changes. **Without commit, the inserted rows are
  lost** when the program ends.
- `con.close()` — closes the database.

Output:

```
5 rows inserted
```

### Fetch data from the database into CSV

Now we ask the database a question with SQL — *which users earn more than
5000?* — and save the answer as a CSV file.

```python
import csv
import sqlite3

con = sqlite3.connect('users.db')
cur = con.cursor()

cur.execute('SELECT * FROM users WHERE salary > 5000')
rows = cur.fetchall()

header = [col[0] for col in cur.description]

con.close()

with open('high_salaries.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)

print(len(rows), 'rows written to high_salaries.csv')
```

- `cur.execute('SELECT ...')` — runs the query.
- `cur.fetchall()` — returns all result rows as a list of tuples.
- `cur.description` — information about the result columns. The first item of
  each entry is the column name. The line
  `[col[0] for col in cur.description]` is a *list comprehension*; it collects
  the names into a list: `['id', 'first_name', ...]`.
- `csv.writer` — the partner of `csv.reader`. It writes lists or tuples.

Output:

```
3 rows written to high_salaries.csv
```

The file `high_salaries.csv`:

```
id,first_name,last_name,occupation,salary
1,Robert,Brown,programmer,5200
4,John,Doe,doctor,6100
5,Alice,Johnson,engineer,5500
```

### The same without Python: the `sqlite3` tool

SQLite also has a command line tool, `sqlite3`. (On Windows you may need to
download it from the SQLite website.)

Import a CSV file into a new table:

```
$ sqlite3 test.db
sqlite> .import --csv data/users.csv users
sqlite> SELECT * FROM users;
```

When the table does not exist yet, `.import` uses the header line for the
column names. But it does not know the types, so **all columns are `TEXT`**.
That is why the Python version, with its own `CREATE TABLE`, is more precise.

Export a table into a CSV file:

```
sqlite> .headers on
sqlite> .mode csv
sqlite> .output users_export.csv
sqlite> SELECT * FROM users;
sqlite> .output stdout
sqlite> .quit
```

- `.headers on` — print the column names.
- `.mode csv` — print results in CSV format.
- `.output users_export.csv` — send the results into a file instead of the
  screen. `.output stdout` switches back to the screen.

Or with one command:

```
$ sqlite3 -header -csv users.db "SELECT * FROM users;" > users_export.csv
```

## Step 14: JSON from a web application

Web applications often give data to other programs as JSON. With the `flask`
module we can write a tiny web application in a few lines. Save it as
`webapp.py`:

```python
import json
from flask import Flask, jsonify

app = Flask(__name__)
app.json.sort_keys = False


def load_users():
    with open('data/users.json') as f:
        data = json.load(f)

    return data['users']


@app.route('/users')
def get_users():
    users = load_users()
    return jsonify(users)
```

- `Flask(__name__)` — creates the application.
- `app.json.sort_keys = False` — by default Flask sorts the keys alphabetically
  (`first_name` before `id`). We keep the original order.
- `@app.route('/users')` — a *decorator*. It says: when someone opens the
  address `/users`, call the function below.
- `jsonify(users)` — turns the Python list into a JSON response and tells the
  browser that the content is JSON (`Content-Type: application/json`).

Start the application from the root folder of the repository:

```
$ flask --app webapp run
```

Flask prints the address, usually `http://127.0.0.1:5000`. Open
`http://localhost:5000/users` in your browser. You see the users as JSON.
The application keeps running until you press `Ctrl+C`.

## Step 15: Fetch JSON from a web application and save it as CSV

Now we play the other side: a program that **downloads** the JSON and saves it
as CSV. We use the `httpx` module to send HTTP requests.

Keep the Flask application from Step 14 running. Open a **second** terminal and
run this script:

```python
import csv
import httpx

r = httpx.get('http://localhost:5000/users')
r.raise_for_status()

users = r.json()

with open('users_from_web.csv', 'w', newline='') as f:
    fieldnames = ['id', 'first_name', 'last_name', 'occupation', 'salary']
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(users)

print(len(users), 'users saved to users_from_web.csv')
```

- `httpx.get(url)` — sends a GET request, the same thing a browser does when
  you open an address.
- `r.raise_for_status()` — if the server answered with an error (for example
  `404 Not Found`), the script stops with a clear message instead of
  continuing with bad data.
- `r.json()` — converts the JSON text of the response into Python data. It is
  the same as `json.loads(r.text)`, only shorter.
- The rest is the same as in Step 6.

Output:

```
5 users saved to users_from_web.csv
```

> **Tip:** If you see `ConnectError`, the Flask application is not running.
> Start it first (Step 14).

You can also test the web application from the command line with `curl`:

```
$ curl http://localhost:5000/users
```

## Step 16: Show CSV data in the console

Sometimes we only want to *look* at the data in the terminal. The `rich` module
draws nice tables with colours.

```python
import csv
from datetime import date

from rich import box
from rich.console import Console
from rich.table import Table

with open('data/users.csv', newline='') as f:
    reader = csv.DictReader(f)
    users = list(reader)

table = Table(title='Users', box=box.MINIMAL,
              caption=str(date.today()), caption_justify='left')

table.add_column('Id', style='cyan')
table.add_column('First name')
table.add_column('Last name')
table.add_column('Occupation', style='green')
table.add_column('Salary', justify='right', style='yellow')

for user in users:
    table.add_row(user['id'], user['first_name'], user['last_name'],
                  user['occupation'], user['salary'])

console = Console()
console.print(table)
```

- First we read the data, like before.
- `Table(...)` — creates an empty table with a title. `box.MINIMAL` chooses a
  simple border style. The caption below the table shows today's date.
- `add_column(...)` — adds a column. `style` sets the colour, and
  `justify='right'` aligns numbers to the right, as is usual.
- `add_row(...)` — adds one row. `rich` expects strings, and the CSV values
  already are strings.
- `console.print(table)` — draws the table.

Output (in colour in a real terminal):

```
                        Users
     ╷            ╷           ╷            ╷
  Id │ First name │ Last name │ Occupation │ Salary
╶────┼────────────┼───────────┼────────────┼────────╴
  1  │ Robert     │ Brown     │ programmer │   5200
  2  │ Pamela     │ Kyle      │ writer     │   4100
  3  │ Lucy       │ Smith     │ teacher    │   3900
  4  │ John       │ Doe       │ doctor     │   6100
  5  │ Alice      │ Johnson   │ engineer   │   5500
     ╵            ╵           ╵            ╵
2026-12-16
```

## Step 17: Optional: generate your own test data

Five users are enough for learning. But sometimes you want to test your script
with more data. The `faker` module creates realistic fake names, jobs,
addresses, and more.

```python
import csv
import random
from faker import Faker

faker = Faker()

with open('my_users.csv', 'w', newline='') as f:
    fieldnames = ['id', 'first_name', 'last_name', 'occupation', 'salary']
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()

    for i in range(1, 101):
        writer.writerow({
            'id': i,
            'first_name': faker.first_name(),
            'last_name': faker.last_name(),
            'occupation': faker.job(),
            'salary': random.randint(20, 80) * 100,
        })

print('my_users.csv created')
```

- `Faker()` — creates a generator of fake data.
- `range(1, 101)` — the numbers 1 to 100 (the end, 101, is not included). So
  we get 100 users.
- `faker.first_name()`, `faker.job()` — return a new random value every time.
- `random.randint(20, 80) * 100` — a random salary between 2000 and 8000, in
  steps of 100.

The file has the same columns as `data/users.csv`. To try the other scripts
with it, change `data/users.csv` to `my_users.csv` in the script.

Look at the first lines of the file. Some jobs contain a comma, for example
`"Civil engineer, consulting"`. The `csv` module put such values in quotes
automatically, so the file is still correct. This is why we use the `csv`
module and never split lines with `line.split(',')`.

> **Note:** Faker gives different data every time. Your file will contain
> other names than your neighbour's file.

## Step 18: Summary and exercises

### What we used

| Format | Read | Write |
|---|---|---|
| CSV | `csv.reader`, `csv.DictReader` | `csv.writer`, `csv.DictWriter` |
| JSON | `json.load` | `json.dump` |
| XML | `ET.parse`, `findall`, `findtext` | `ET.Element`, `ET.SubElement`, `tree.write` |
| XLSX | `openpyxl.load_workbook` | `openpyxl.Workbook`, `sheet.append`, `book.save` |
| HTML | — | `jinja2` template, `template.render` |
| SQLite | `cursor.execute`, `fetchall` | `cursor.executemany`, `con.commit` |
| Web (JSON) | `httpx.get`, `r.json()` | `flask`, `jsonify` |
| Console | — | `rich.table.Table` |

### Things to remember

- Open CSV files with `newline=''`.
- CSV and XML store **everything as text**. Convert numbers with `int()` or
  `float()` when you need them, especially before writing JSON, Excel, or a
  database.
- Every transformation has the same three parts: **read** the data into
  Python lists and dictionaries, **change** what you need, **write** the data
  in the new format.
- Write output into new files; keep the original data unchanged.
- Do not forget `con.commit()` when you change a SQLite database.

### Exercises

1. Write a script that reads `users.xlsx` (from Step 4) with
   `openpyxl.load_workbook` and prints every row.
2. Change the CSV to JSON script so that it only saves users with a salary of
   at least 5000.
3. Write a script that reads `data/users.xml` and prints the average salary.
4. Write an XML to HTML script: read the users from `data/users.xml` and use
   the Jinja template from Step 12.
5. Add a new address `/users/<int:user_id>` to the Flask application that
   returns only one user.
6. Generate 1000 users with Faker, load them into SQLite, and use SQL to find
   the five highest salaries.
