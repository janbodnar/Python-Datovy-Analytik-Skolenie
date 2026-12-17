# psycopg

Psycopg is the most popular PostgreSQL database adapter for the Python programming  
language. This document covers **Psycopg 3**. The package is called `psycopg`; the older  
version 2 is a separate package called `psycopg2`.  

Its main features are:

- a complete implementation of the Python DB API 2.0 specification (PEP 249)
- thread safety: several threads can share the same connection
- support for both synchronous and asynchronous (`asyncio`) code
- server-side parameter binding, fast `COPY` support, and connection pooling

## Basic terms

1. **Connection**: An open communication channel between your program (the client) and the  
   database server. You need a connection to send commands and receive results.  
2. **Cursor**: An object created from a connection that executes queries and lets you walk  
   through (traverse) the returned rows one by one or in batches.  
3. **Query**: A request sent to the database, written in SQL. A query can read data  
   (`SELECT`), change data (`INSERT`, `UPDATE`, `DELETE`), or change the database structure  
   (`CREATE TABLE`, `DROP TABLE`).  
4. **Result set**: The rows returned by a query. In Psycopg, each row is a Python tuple by  
   default.  
5. **Transaction**: A group of commands that succeed or fail together. Changes made in a  
   transaction become permanent only after a *commit*; a *rollback* discards them.  

## Installation

```
pip install "psycopg[binary,pool]"
```

- `binary` installs a precompiled C implementation together with the `libpq` client  
  library, so you do not need a C compiler or a separate PostgreSQL client installation.  
- `pool` installs the `psycopg_pool` package for connection pooling.  

You also need a running PostgreSQL server. The examples use a database called `testdb`;  
you can create it with `createdb testdb` or with `CREATE DATABASE testdb;` in `psql`.  

## Connecting

The connection string lists the connection parameters as `key=value` pairs:  

```python
cs = "host=localhost dbname=testdb user=postgres password=s$cret"
```

The same parameters can be given as keyword arguments or as a URI:  

```python
con = psycopg.connect(host='localhost', dbname='testdb', user='postgres', password='s$cret')
con = psycopg.connect("postgresql://postgres:s$cret@localhost:5432/testdb")
```

> [!TIP]
> The password is hard-coded here only to keep the examples short. In real programs read it  
> from an environment variable (`os.environ`), or rely on libpq's `PGPASSWORD` variable or  
> `.pgpass` file.

## Scalar value

A scalar value is a single value, such as the PostgreSQL version.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute('SELECT version()')

        version = cur.fetchone()[0]
        print(version)
```

The `with` statements make sure that the cursor and the connection are closed when the block  
ends, even if an error occurs. `fetchone` returns a single row as a tuple; `[0]` takes its  
first (and only) column.  

### The connection's execute shortcut

The connection's `execute` method creates a cursor, executes the query, and returns the  
cursor. This saves one line of code.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.execute('SELECT version()') as cur:

        version = cur.fetchone()[0]
        print(version)
```

### Handling errors

All Psycopg exceptions derive from `psycopg.Error`. `psycopg.OperationalError` is raised,  
for example, when the server cannot be reached or the password is wrong.  

```python
import sys
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

try:
    with psycopg.connect(cs) as con:

        with con.cursor() as cur:

            cur.execute('SELECT version()')
            print(cur.fetchone()[0])

except psycopg.OperationalError as e:
    print(f'Connection problem: {e}', file=sys.stderr)
    sys.exit(1)

except psycopg.Error as e:
    print(f'Database error: {e}', file=sys.stderr)
    sys.exit(1)
```

Without context managers, you have to close the cursor and the connection yourself in  
`finally` blocks. Note that `con` and `cur` must be set to `None` first; otherwise the  
`finally` block raises a `NameError` when `connect` or `cursor` fails.  

```python
import sys
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

con = None
cur = None

try:
    con = psycopg.connect(cs)
    cur = con.cursor()

    cur.execute('SELECT version()')
    print(cur.fetchone()[0])

except psycopg.Error as e:
    print(f'Error: {e}', file=sys.stderr)
    sys.exit(1)

finally:
    if cur:
        cur.close()

    if con:
        con.close()
```

The `with` version is shorter and safer; prefer it.  

## execute

The `execute` method executes a single query or command.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("DROP TABLE IF EXISTS cars")
        cur.execute("CREATE TABLE cars(id SERIAL PRIMARY KEY, name VARCHAR(255), price INT)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Audi', 52642)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Mercedes', 57127)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Skoda', 9000)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Volvo', 29000)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Bentley', 350000)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Citroen', 21000)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Hummer', 41400)")
        cur.execute("INSERT INTO cars(name, price) VALUES('Volkswagen', 21600)")
```

`SERIAL` makes PostgreSQL generate the `id` values automatically (1, 2, 3, ...). The changes  
are saved because the `with psycopg.connect(...)` block commits the transaction when it ends  
without an error. See [Transactions and autocommit](#transactions-and-autocommit).  

## executemany

The `executemany` method runs the same command once for each item in a sequence of  
parameters. This is the usual way to insert many rows.  

```python
import psycopg

cars = (
    ('Audi', 52642),
    ('Mercedes', 57127),
    ('Skoda', 9000),
    ('Volvo', 29000),
    ('Bentley', 350000),
    ('Citroen', 21000),
    ('Hummer', 41400),
    ('Volkswagen', 21600)
)

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("DROP TABLE IF EXISTS cars")
        cur.execute(
            "CREATE TABLE cars(id SERIAL PRIMARY KEY, name VARCHAR(255), price INT)")

        query = "INSERT INTO cars(name, price) VALUES (%s, %s)"
        cur.executemany(query, cars)
```

The `%s` placeholders are filled with the values from each tuple. We let `SERIAL` generate  
the ids. If you insert explicit ids into a `SERIAL` column, the internal sequence is not  
advanced, and a later insert without an id fails with a duplicate key error.  

## Last inserted row id

PostgreSQL has no "last row id" function for the cursor. Instead, add a `RETURNING`  
clause to the `INSERT` statement and fetch the returned value.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("DROP TABLE IF EXISTS words")
        cur.execute("CREATE TABLE words(id SERIAL PRIMARY KEY, word VARCHAR(255))")
        cur.execute("INSERT INTO words(word) VALUES('forest')")
        cur.execute("INSERT INTO words(word) VALUES('cloud')")

        cur.execute("INSERT INTO words(word) VALUES('valley') RETURNING id")
        last_row_id = cur.fetchone()[0]

        print(f"The id of the last inserted row is {last_row_id}")
```

`fetchone` reads the result of the most recent `execute` call only.  

## fetchall

The `fetchall` method returns all remaining rows of the result set as a list of tuples.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("SELECT * FROM cars")
        rows = cur.fetchall()

        for row in rows:
            print(f"{row[0]} {row[1]} {row[2]}")
```

`fetchall` loads all rows into memory at once. For large tables, use `fetchmany(size)` or  
iterate over the cursor.  

## fetchone

The `fetchone` method returns the next row, or `None` when there are no more rows.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("SELECT * FROM cars")

        while True:

            row = cur.fetchone()

            if row is None:
                break

            print(f"{row[0]} {row[1]} {row[2]}")
```

Compare with `None` using `is`, not `==`.  

A cursor is also iterable, which is the simplest way to go through all rows:  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.execute("SELECT * FROM cars") as cur:

        for row in cur:
            print(f"{row[0]} {row[1]} {row[2]}")
```

Fetching a single row:  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.execute("SELECT * FROM cars WHERE id = 1") as cur:

        row = cur.fetchone()
        print(f"{row[0]} {row[1]} {row[2]}")
```

## Dictionary rows

By default, rows are tuples and columns are accessed by position. With the `dict_row` row  
factory, each row is a dictionary and columns are accessed by name.  

```python
import psycopg
from psycopg.rows import dict_row

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor(row_factory=dict_row) as cur:

        cur.execute("SELECT * FROM cars")

        for row in cur.fetchall():
            print(f"{row['id']} {row['name']} {row['price']}")
```

The row factory can also be set for the whole connection:  
`psycopg.connect(cs, row_factory=dict_row)`. Other factories include `namedtuple_row`  
(access with `row.name`) and `class_row` (creates instances of your own class).  

## Parameterized queries

Never put values into SQL with f-strings or `+`. This leads to SQL injection attacks and to  
errors with quotes in strings. Pass the values separately and use placeholders; Psycopg  
sends them to the server safely.  

Psycopg uses `%s` as the placeholder for **every** data type (numbers, strings, dates, ...),  
so do not write `%d` or put quotes around `%s`.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

car_id = 1
new_price = 62300

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("UPDATE cars SET price = %s WHERE id = %s", (new_price, car_id))

        print(f"Number of rows updated: {cur.rowcount}")
```

The parameters are always passed as a sequence, even if there is just one value: `(car_id,)`  
— note the trailing comma that makes it a tuple.  

Named placeholders use the `%(name)s` syntax and a dictionary:  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

car_id = 3

with psycopg.connect(cs) as con:

    with con.execute("SELECT * FROM cars WHERE id = %(id)s", {'id': car_id}) as cur:

        row = cur.fetchone()
        print(f'{row[0]} {row[1]} {row[2]}')
```

Placeholders work only for values. Table and column names cannot be parameters; use the  
`psycopg.sql` module (`sql.Identifier`) for those.  

## Metadata

Metadata is information about the data, such as the column names of a result set. It is  
available in the cursor's `description` attribute.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.execute('SELECT * FROM cars') as cur:

        col_names = [col.name for col in cur.description]
        print(col_names)
        print(f'Number of rows: {cur.rowcount}')
```

The list of tables can be read from the `information_schema`:  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.execute("""SELECT table_name FROM information_schema.tables
            WHERE table_schema = 'public'""") as cur:

        for row in cur:
            print(row[0])
```

## Transactions and autocommit

This is the area where beginners are most often surprised, so it is worth understanding well.  

### The default: autocommit is off

By default, a Psycopg connection is **not** in autocommit mode. The first command you  
execute (even a `SELECT`) automatically starts a transaction (Psycopg sends `BEGIN`).  
All following commands belong to the same transaction until you call:  

- `con.commit()` — makes the changes permanent
- `con.rollback()` — discards the changes

If the connection is closed without a commit, the changes are **lost**:  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

con = psycopg.connect(cs)
con.execute("UPDATE cars SET price = 0 WHERE id = 1")
con.close()  # no commit: the update is discarded
```

The manual way of working with transactions:  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

con = psycopg.connect(cs)

try:
    con.execute("UPDATE cars SET price = price - 1000 WHERE id = 1")
    con.execute("UPDATE cars SET price = price + 1000 WHERE id = 2")
    con.commit()

except psycopg.Error:
    con.rollback()
    raise

finally:
    con.close()
```

Both updates are saved, or neither is.  

### The connection as a context manager

In Psycopg 3, `with psycopg.connect(...) as con:` does the work for you. When the block ends:  

- without an exception — the transaction is **committed**
- with an exception — the transaction is **rolled back**
- in both cases the connection is **closed**

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    con.execute("UPDATE cars SET price = price - 1000 WHERE id = 1")
    con.execute("UPDATE cars SET price = price + 1000 WHERE id = 2")

# committed and closed here
```

This is why the earlier examples saved their data without calling `commit`.  

> [!NOTE]
> In psycopg2 the `with` block committed but did **not** close the connection. In Psycopg 3 it  
> also closes it.

### Errors inside a transaction

When a command fails inside a transaction, PostgreSQL marks the whole transaction as failed.  
Every following command raises `InFailedSqlTransaction` until you call `rollback()`. In  
other words, after an error you must roll back before you can continue using the connection.  

### Autocommit mode

In autocommit mode every command is committed immediately, as if it were its own  
transaction; `commit` and `rollback` have nothing to do. Turn it on when connecting or  
with the `autocommit` property (only while no transaction is in progress):  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs, autocommit=True) as con:

    con.execute("CREATE DATABASE testdb2")
```

Autocommit is required for commands that PostgreSQL refuses to run inside a transaction,  
such as `CREATE DATABASE`, `DROP DATABASE`, or `VACUUM`. It is also a good choice for  
long-running programs that mostly read data: without it, a connection that ran a `SELECT`  
and was not committed stays "idle in transaction", which can hold locks and block  
maintenance on the server.  

### Transaction blocks

The `con.transaction()` context manager marks exactly which commands belong together. It  
commits when the block ends normally and rolls back if an exception occurs. It works in  
both modes and is the recommended style when combined with autocommit.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs, autocommit=True) as con:

    with con.transaction():
        con.execute("UPDATE cars SET price = price - 1000 WHERE id = 1")
        con.execute("UPDATE cars SET price = price + 1000 WHERE id = 2")

    # each command outside the block is committed immediately
    con.execute("UPDATE cars SET price = 21500 WHERE id = 6")
```

Transaction blocks can be nested. An inner block is implemented with a savepoint, so it can  
be rolled back without losing the work of the outer block.  

```python
with con.transaction():
    con.execute("INSERT INTO cars(name, price) VALUES('Tesla', 45000)")

    try:
        with con.transaction():
            con.execute("INSERT INTO cars(id, name, price) VALUES(1, 'Duplicate', 0)")
    except psycopg.errors.UniqueViolation:
        print("Inner block rolled back; Tesla is still inserted")
```

## COPY TO

The PostgreSQL `COPY` command moves large amounts of data between a table and a file much  
faster than `INSERT`/`SELECT`. The cursor's `copy` method gives access to it. The following  
example exports the `cars` table to a CSV file.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        with open('cars.csv', 'wb') as f:

            with cur.copy("COPY cars TO STDOUT WITH (FORMAT CSV, HEADER)") as copy:

                for data in copy:
                    f.write(data)
```

The data arrives as raw bytes, so the file is opened in binary mode (`'wb'`).  

## COPY FROM

The next example loads the CSV file into a new table `cars2`.  

```python
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("DROP TABLE IF EXISTS cars2")
        cur.execute("CREATE TABLE cars2(id INT PRIMARY KEY, name VARCHAR(255), price INT)")

        with open('cars.csv', 'r', encoding='utf-8') as f:

            with cur.copy("COPY cars2 FROM STDIN WITH (FORMAT CSV, HEADER)") as copy:

                for line in f:
                    copy.write(line)
```

Here the file content is passed to PostgreSQL unchanged, and the server parses the CSV.  

With `write_row` you send Python values instead, and Psycopg converts them. This is useful  
when you need to process or validate the data in Python first. The `csv` module parses the  
file correctly (including quoted values with commas); the header line is skipped with `next`.  

```python
import csv
import psycopg

cs = "host=localhost dbname=testdb user=postgres password=s$cret"

with psycopg.connect(cs) as con:

    with con.cursor() as cur:

        cur.execute("DROP TABLE IF EXISTS cars2")
        cur.execute("CREATE TABLE cars2(id INT PRIMARY KEY, name VARCHAR(255), price INT)")

        with open('cars.csv', 'r', encoding='utf-8', newline='') as f:

            reader = csv.reader(f)
            next(reader)  # skip the header

            with cur.copy("COPY cars2(id, name, price) FROM STDIN") as copy:

                for car_id, name, price in reader:
                    copy.write_row((int(car_id), name, int(price)))
```

## Comparison with sqlite3

Python's built-in `sqlite3` module follows the same DB API 2.0 specification, so most code  
looks similar. The differences below are the ones you are most likely to run into.  

| Feature | psycopg (PostgreSQL) | sqlite3 (SQLite 3) |
|---|---|---|
| Database type | Client/server; a separate PostgreSQL server must be running | Embedded; the whole database is a single local file |
| Installation | `pip install "psycopg[binary]"` | Part of the Python standard library |
| Connecting | `psycopg.connect("host=... dbname=... user=...")` | `sqlite3.connect('test.db')` or `':memory:'` |
| Positional placeholder | `%s` | `?` |
| Named placeholder | `%(name)s` | `:name` |
| Default transaction behaviour | Autocommit off; `BEGIN` is sent before the first command of **any** kind, including `SELECT` | Autocommit off (legacy mode); `BEGIN` is sent implicitly only before `INSERT`, `UPDATE`, `DELETE`, `REPLACE` |
| Turning on autocommit | `connect(..., autocommit=True)` or `con.autocommit = True` | `isolation_level=None`; Python 3.12+ also `connect(..., autocommit=True)` |
| Explicit transaction block | `with con.transaction():` (nestable, uses savepoints) | No built-in helper; run `BEGIN`/`SAVEPOINT` yourself |
| `with connect(...) as con:` | Commits or rolls back, **and closes** the connection | Commits or rolls back, but does **not** close the connection |
| Cursor as context manager | Yes: `with con.cursor() as cur:` | No; use `contextlib.closing(con.cursor())` |
| `con.execute()` shortcut | Yes | Yes |
| Last inserted id | `INSERT ... RETURNING id` | `cur.lastrowid` (or `RETURNING` since SQLite 3.35) |
| Dictionary-like rows | `row_factory=dict_row` | `con.row_factory = sqlite3.Row` |
| `rowcount` after `SELECT` | Number of rows returned | `-1` |
| Bulk loading | `COPY` via `cur.copy()` — very fast | `executemany` inside one transaction |
| Data types | Strict; values must match the column type | Flexible (type affinity); a column can store any type |
| Concurrent writers | Many, thanks to row-level locking and MVCC | One writer at a time (the database is locked for writing) |
| Sharing between threads | A connection can be shared by threads | Connection is bound to its creating thread by default (`check_same_thread=True`) |
| Async support | Built in: `psycopg.AsyncConnection` | Not built in (third-party `aiosqlite`) |
| Connection pooling | `psycopg_pool` package | Rarely needed |
| Typical use | Web applications, multi-user systems, large data | Desktop and mobile apps, tests, prototypes, small tools |

The same query in both libraries:  

```python
# psycopg
cur.execute("SELECT * FROM cars WHERE price > %s", (30000,))

# sqlite3
cur.execute("SELECT * FROM cars WHERE price > ?", (30000,))
```
