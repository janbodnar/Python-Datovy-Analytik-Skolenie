# SQL basics in PostgreSQL  

**SQL** (Structured Query Language) is the language we use to talk to a  
relational database. With SQL we ask questions like *"Which countries have more  
than 100 million people?"* or *"How many countries are there on each  
continent?"*, and the database answers with a table of results.  

This guide is for beginners. We use one small table of countries for the whole  
guide, start with the simplest query, and add one new idea at a time. Every  
query is followed by the result it produces, so you can check your own output.  
The examples were tested with PostgreSQL 18, and they work in older versions  
too.  

## Tables, rows and columns  

A relational database stores data in **tables**. A table looks like a  
spreadsheet:  

- each **column** has a name and a data type (text, number, date, ...)  
- each **row** is one record, here one country  

This is a small part of the `countries` table we will use:  

| id | name          | continent     | capital    | population | area_km2 | eu_member |  
|----|---------------|---------------|------------|------------|----------|-----------|  
| 1  | China         | Asia          | Beijing    | 1410000000 | 9597000  | false     |  
| 2  | India         | Asia          | New Delhi  | 1441000000 | 3287000  | false     |  
| 3  | United States | North America | Washington | 335000000  | 9834000  | false     |  

The `id` column is the **primary key**: a unique number that identifies each  
row. No two rows can have the same `id`.  

## Setup: load the sample data  

The data lives in the file [data/countries.sql](data/countries.sql). It holds  
32 countries with these columns:  

| column       | meaning                                         |  
|--------------|-------------------------------------------------|  
| `id`         | unique row number (primary key)                 |  
| `name`       | name of the country                             |  
| `continent`  | continent where the country lies                |  
| `capital`    | capital city (empty, `NULL`, for Nauru)         |  
| `population` | number of inhabitants (approximate)             |  
| `area_km2`   | area in square kilometres (approximate)         |  
| `eu_member`  | `true` if the country is in the European Union  |  

Create a database and load the file from the command line:  

```bash
createdb testdb
psql -d testdb -f data/countries.sql
```

Then open an interactive SQL prompt:  

```bash
psql -d testdb
```

You can also run the queries in a graphical tool such as pgAdmin or DBeaver.  
How to connect to PostgreSQL from Python is described in  
[postgresql.md](postgresql.md).  

> **Tip:** The file deletes and recreates the table every time you run it. If  
> you break the data while experimenting, just load the file again.  

A few rules before we start:  

- A statement ends with a semicolon `;`.  
- SQL keywords are not case sensitive: `SELECT` and `select` are the same. We  
  write keywords in capitals so they stand out.  
- Text values go in **single quotes**: `'Europe'`.  
- Two dashes start a comment: `-- this is ignored`.  

## Your first query: SELECT  

`SELECT` reads data from a table. The star `*` means "all columns".  

```sql
SELECT * FROM countries LIMIT 5;
```

```
 id |     name      |   continent   |  capital   | population | area_km2 | eu_member 
----+---------------+---------------+------------+------------+----------+-----------
  1 | China         | Asia          | Beijing    | 1410000000 |  9597000 | f
  2 | India         | Asia          | New Delhi  | 1441000000 |  3287000 | f
  3 | United States | North America | Washington |  335000000 |  9834000 | f
  4 | Indonesia     | Asia          | Jakarta    |  279000000 |  1905000 | f
  5 | Pakistan      | Asia          | Islamabad  |  245000000 |   882000 | f
(5 rows)
```

`LIMIT 5` shows only the first five rows, so the output stays short. We explain  
it in more detail later. In `psql`, `t` and `f` mean `true` and `false`.  

### Choosing columns  

Usually we do not need every column. List the columns you want, separated by  
commas:  

```sql
SELECT name, capital FROM countries LIMIT 5;
```

```
     name      |  capital   
---------------+------------
 China         | Beijing
 India         | New Delhi
 United States | Washington
 Indonesia     | Jakarta
 Pakistan      | Islamabad
(5 rows)
```

### Renaming columns with AS  

`AS` gives a column a different name in the output. The table itself does not  
change.  

```sql
SELECT name AS country, population AS people FROM countries LIMIT 3;
```

```
    country    |   people   
---------------+------------
 China         | 1410000000
 India         | 1441000000
 United States |  335000000
(3 rows)
```

If the new name contains spaces or capital letters, put it in **double  
quotes**. Double quotes are for names of columns and tables; single quotes are  
for text values.  

```sql
SELECT name AS "Country name", capital AS "Capital city" FROM countries LIMIT 3;
```

```
 Country name  | Capital city 
---------------+--------------
 China         | Beijing
 India         | New Delhi
 United States | Washington
(3 rows)
```

## Filtering rows with WHERE  

`WHERE` keeps only the rows that meet a condition. Here we want countries with  
more than 200 million people:  

```sql
SELECT name, population FROM countries WHERE population > 200000000;
```

```
     name      | population 
---------------+------------
 China         | 1410000000
 India         | 1441000000
 United States |  335000000
 Indonesia     |  279000000
 Pakistan      |  245000000
 Nigeria       |  227000000
 Brazil        |  216000000
(7 rows)
```

> **Note:** PostgreSQL 16 and newer also accept `200_000_000` with underscores,  
> which is easier to read. We write plain numbers so the examples work in every  
> version.  

### Comparison operators  

| operator   | meaning                   |  
|------------|---------------------------|  
| `=`        | equal                     |  
| `<>`, `!=` | not equal                 |  
| `<`, `>`   | less than, greater than   |  
| `<=`, `>=` | less or equal, greater or equal |  

Comparing text works the same way. Remember the single quotes:  

```sql
SELECT name, continent FROM countries WHERE continent = 'Oceania';
```

```
    name     | continent 
-------------+-----------
 Australia   | Oceania
 New Zealand | Oceania
 Nauru       | Oceania
(3 rows)
```

Countries smaller than 100,000 km²:  

```sql
SELECT name, area_km2 FROM countries WHERE area_km2 < 100000;
```

```
   name   | area_km2 
----------+----------
 Slovakia |    49000
 Nauru    |       21
(2 rows)
```

### Combining conditions: AND, OR, NOT  

- `AND`: both conditions must be true  
- `OR`: at least one condition must be true  
- `NOT`: reverses a condition  

European countries with more than 60 million people:  

```sql
SELECT name, continent, population
FROM countries
WHERE continent = 'Europe' AND population > 60000000;
```

```
      name      | continent | population 
----------------+-----------+------------
 Russia         | Europe    |  144000000
 Germany        | Europe    |   84000000
 France         | Europe    |   68400000
 United Kingdom | Europe    |   68300000
(4 rows)
```

A query can span several lines. The database reads it until the semicolon.  

Countries in Oceania or South America:  

```sql
SELECT name, continent
FROM countries
WHERE continent = 'Oceania' OR continent = 'South America';
```

```
    name     |   continent   
-------------+---------------
 Brazil      | South America
 Argentina   | South America
 Australia   | Oceania
 New Zealand | Oceania
 Nauru       | Oceania
(5 rows)
```

European countries that are **not** in the EU. The column `eu_member` is  
already true or false, so we can use it as a condition directly:  

```sql
SELECT name, eu_member
FROM countries
WHERE NOT eu_member AND continent = 'Europe';
```

```
      name      | eu_member 
----------------+-----------
 Russia         | f
 United Kingdom | f
 Norway         | f
(3 rows)
```

> **Tip:** When you mix `AND` and `OR`, use parentheses to make the meaning  
> clear: `WHERE (continent = 'Asia' OR continent = 'Africa') AND population > 100000000`.  

### IN: match one of several values  

`IN` is a shorter way to write many `OR` conditions. This query returns the same  
rows as the `OR` example above:  

```sql
SELECT name, continent
FROM countries
WHERE continent IN ('Oceania', 'South America');
```

```
    name     |   continent   
-------------+---------------
 Brazil      | South America
 Argentina   | South America
 Australia   | Oceania
 New Zealand | Oceania
 Nauru       | Oceania
(5 rows)
```

`NOT IN` excludes the listed values:  

```sql
SELECT name
FROM countries
WHERE name NOT IN ('China', 'India') AND population > 250000000;
```

```
     name      
---------------
 United States
 Indonesia
(2 rows)
```

### BETWEEN: values in a range  

`BETWEEN a AND b` includes both ends of the range, so it means the same as  
`>= a AND <= b`.  

```sql
SELECT name, population
FROM countries
WHERE population BETWEEN 100000000 AND 150000000;
```

```
    name     | population 
-------------+------------
 Russia      |  144000000
 Mexico      |  129000000
 Ethiopia    |  127000000
 Japan       |  124000000
 Philippines |  114000000
 Egypt       |  113000000
 Vietnam     |  100300000
(7 rows)
```

### LIKE: search in text  

`LIKE` compares text with a pattern. Two characters have a special meaning:  

- `%` matches any number of characters (also none)  
- `_` matches exactly one character  

Names that start with S:  

```sql
SELECT name FROM countries WHERE name LIKE 'S%';
```

```
     name     
--------------
 South Africa
 South Korea
 Spain
 Slovakia
(4 rows)
```

Names that end with *land*:  

```sql
SELECT name FROM countries WHERE name LIKE '%land';
```

```
    name     
-------------
 Poland
 New Zealand
(2 rows)
```

Names whose second letter is *r*:  

```sql
SELECT name FROM countries WHERE name LIKE '_r%';
```

```
   name    
-----------
 Brazil
 France
 Argentina
(3 rows)
```

`LIKE` is case sensitive. PostgreSQL also has `ILIKE`, which ignores case:  

```sql
SELECT name FROM countries WHERE name ILIKE '%united%';
```

```
      name      
----------------
 United States
 United Kingdom
(2 rows)
```

### NULL: a missing value  

`NULL` means "no value" or "unknown". Nauru has no official capital, so its  
`capital` column is `NULL`. To find such rows, use `IS NULL`:  

```sql
SELECT name, capital FROM countries WHERE capital IS NULL;
```

```
 name  | capital 
-------+---------
 Nauru | 
(1 row)
```

A common beginner mistake is to write `= NULL`. It does not raise an error, but  
it never matches anything, because `NULL` is not equal to anything, not even to  
another `NULL`:  

```sql
SELECT COUNT(*) FROM countries WHERE capital = NULL;
```

```
 count 
-------
     0
(1 row)
```

Always use `IS NULL` and `IS NOT NULL`.  

### Optional: regular expressions  

Here's a cheat sheet of basic PostgreSQL regex patterns. Each one is shown as a query on the `name` column of your `countries` table. There's no PostgreSQL install on this machine, so I didn't run the queries against a database. I worked out the "Matches" column by testing each pattern against the 32 names in [countries.sql](countries.sql).

## Match operators

| Operator | Meaning |
|---|---|
| `~` | matches regex (case-sensitive) |
| `~*` | matches regex (ignores case) |
| `!~` | does not match (case-sensitive) |
| `!~*` | does not match (ignores case) |

## Patterns (`SELECT name FROM countries WHERE …`)

| # | Condition | Concept | Matches |
|---|---|---|---|
| 1 | `name ~ '^S'` | `^` start of string | South Africa, South Korea, Spain, Slovakia |
| 2 | `name ~ 'a$'` | `$` end of string | China, India, Kenya, Canada, … (13 rows) |
| 3 | `name ~* '^[aeiou]'` | character class + `~*` ignores case | India, Italy, Egypt, Ethiopia, Argentina, … (9 rows) |
| 4 | `name ~ ' '` | literal character (a space) | United States, United Kingdom, South Africa, South Korea, New Zealand |
| 5 | `name !~* 'a'` | negated match | Mexico, Philippines, Egypt, Turkey, United Kingdom |
| 6 | `name ~ '^.{4,5}$'` | `.` any character, `{m,n}` repeat count | China, India, Japan, Egypt, Italy, Kenya, Spain, Nauru |
| 7 | `name ~ '^(United\|South\|New) '` | group `( )` + choice `\|` | the 5 two-word names |
| 8 | `name ~ 'land$\|ia$'` | choice between endings | Poland, New Zealand, India, Russia, Australia, … (9 rows) |
| 9 | `name ~ '(.)\1'` | back-reference (a doubled letter) | Russia, Philippines |
| 10 | `name ~* 'a.*a.*a'` | `.*` any number of characters | Canada, Australia |
| 11 | `name ~ '^[A-Z][a-z]+$'` | `+` one or more | all 27 one-word names |
| 12 | `name ~ '\mK'` | `\m` start of a word (`\M` is end of a word) | Kenya, South Korea, United Kingdom |
| 13 | `name ~ '[0-9]'` | digit class (same as `\d`) | *(none)*, useful for data checks |
| 14 | `name ~ '[^a-zA-Z ]'` | `[^…]` any character not listed | *(none)*, all names are letters and spaces only |

In the table, `\|` stands for a plain `|`. The backslash is only there because of Markdown, so type `'^(United|South|New) '` in SQL.

## Regex functions

| Function | Example | Result |
|---|---|---|
| `regexp_replace` | `regexp_replace('Slovakia', '[aeiou]', '', 'g')` | `Slvk` |
| `regexp_replace` with groups | `regexp_replace('United States', '^(\w+) (\w+)$', '\2, \1')` | `States, United` |
| `substring … from` | `substring('South Africa' from '^\w+')` | `South` |
| `regexp_split_to_array` | `regexp_split_to_array('New Zealand', '\s+')` | `{New,Zealand}` |
| `regexp_matches` | `regexp_matches('United Kingdom', '[A-Z]', 'g')` | `{U}`, `{K}` (one row each) |
| `regexp_count` (PG 15+) | `regexp_count('Australia', '[aeiou]', 1, 'i')` | `5` |
| `regexp_like` (PG 15+) | `regexp_like('Spain', '^s', 'i')` | `true` |

Here's a query to use the functions on the whole table:

```sql
SELECT name,
       regexp_replace(name, '[aeiou]', '', 'gi') AS no_vowels,
       regexp_count(name, '[aeiou]', 1, 'i')     AS vowels
FROM countries
WHERE name ~ ' '
ORDER BY name;
```

**Note:** PostgreSQL uses `\m` and `\M` for word boundaries, not `\b`. Inside a regex, `\b` means backspace. You can also use `\y` for "start or end of a word."


For more complex patterns, PostgreSQL supports regular expressions with the `~`  
operator. Here `ia$` means "ends with *ia*":  

```sql
SELECT name FROM countries WHERE name ~ 'ia$';
```

```
   name    
-----------
 India
 Indonesia
 Nigeria
 Russia
 Ethiopia
 Australia
 Slovakia
(7 rows)
```

## Sorting with ORDER BY  

Without `ORDER BY`, the database returns rows in no guaranteed order. So far we  
got them in the order they were inserted, but you should not rely on that. To  
sort the result, use `ORDER BY`. The default order is ascending (`ASC`), from  
smallest to largest:  

```sql
SELECT name, population FROM countries ORDER BY population LIMIT 5;
```

```
    name     | population 
-------------+------------
 Nauru       |      12700
 New Zealand |    5200000
 Slovakia    |    5400000
 Norway      |    5500000
 Australia   |   26600000
(5 rows)
```

`DESC` sorts in descending order, from largest to smallest:  

```sql
SELECT name, population FROM countries ORDER BY population DESC LIMIT 5;
```

```
     name      | population 
---------------+------------
 India         | 1441000000
 China         | 1410000000
 United States |  335000000
 Indonesia     |  279000000
 Pakistan      |  245000000
(5 rows)
```

You can sort by several columns. Rows are sorted by the first column, and rows  
with the same value are then sorted by the second one:  

```sql
SELECT name, continent FROM countries ORDER BY continent, name LIMIT 8;
```

```
     name     | continent 
--------------+-----------
 Egypt        | Africa
 Ethiopia     | Africa
 Kenya        | Africa
 Nigeria      | Africa
 South Africa | Africa
 Bangladesh   | Asia
 China        | Asia
 India        | Asia
(8 rows)
```

## Limiting the result with LIMIT and OFFSET  

`LIMIT n` returns at most `n` rows. Together with `ORDER BY`, it answers "top N"  
questions. The three largest European countries by population:  

```sql
SELECT name, population
FROM countries
WHERE continent = 'Europe'
ORDER BY population DESC
LIMIT 3;
```

```
  name   | population 
---------+------------
 Russia  |  144000000
 Germany |   84000000
 France  |   68400000
(3 rows)
```

`OFFSET n` skips the first `n` rows. This gives us places 6 to 10 by  
population, like the second page of a list:  

```sql
SELECT name, population
FROM countries
ORDER BY population DESC
LIMIT 5 OFFSET 5;
```

```
    name    | population 
------------+------------
 Nigeria    |  227000000
 Brazil     |  216000000
 Bangladesh |  173000000
 Russia     |  144000000
 Mexico     |  129000000
(5 rows)
```

## Calculations and functions  

### Arithmetic  

`SELECT` can calculate, even without a table:  

```sql
SELECT 3 + 5 AS result;
```

```
 result 
--------
      8
(1 row)
```

Watch out for division. When both numbers are whole numbers (integers), the  
result is also a whole number and the decimal part is cut off. Write one of  
the numbers with a decimal point to get a decimal result. `%` gives the  
remainder after division.  

```sql
SELECT 10 / 3 AS int_division, 10 / 3.0 AS decimal_division, 10 % 3 AS remainder;
```

```
 int_division |  decimal_division  | remainder 
--------------+--------------------+-----------
            3 | 3.3333333333333333 |         1
(1 row)
```

We can calculate with columns too. Population density is the number of people  
per km²:  

```sql
SELECT name, population / area_km2 AS density
FROM countries
ORDER BY density DESC
LIMIT 5;
```

```
    name     | density 
-------------+---------
 Bangladesh  |    1168
 Nauru       |     604
 South Korea |     517
 India       |     438
 Philippines |     380
(5 rows)
```

Notice that `ORDER BY` can use the new name `density`.  

### Number functions  

```sql
SELECT ROUND(3.14159, 2), POWER(2, 10), SQRT(81), ABS(-5);
```

```
 round | power | sqrt | abs 
-------+-------+------+-----
  3.14 |  1024 |    9 |   5
(1 row)
```

`ROUND` is useful to make big numbers readable. Population in millions with one  
decimal place:  

```sql
SELECT name, ROUND(population / 1000000.0, 1) AS population_millions
FROM countries
ORDER BY population DESC
LIMIT 5;
```

```
     name      | population_millions 
---------------+---------------------
 India         |              1441.0
 China         |              1410.0
 United States |               335.0
 Indonesia     |               279.0
 Pakistan      |               245.0
(5 rows)
```

### Text functions  

```sql
SELECT name, UPPER(name), LOWER(name), LENGTH(name) FROM countries LIMIT 3;
```

```
     name      |     upper     |     lower     | length 
---------------+---------------+---------------+--------
 China         | CHINA         | china         |      5
 India         | INDIA         | india         |      5
 United States | UNITED STATES | united states |     13
(3 rows)
```

`LEFT` takes characters from the start; `SUBSTRING` takes a part from the middle  
(here 3 characters starting at position 2):  

```sql
SELECT name, LEFT(name, 3) AS short_name, SUBSTRING(name FROM 2 FOR 3) AS middle
FROM countries
LIMIT 3;
```

```
     name      | short_name | middle 
---------------+------------+--------
 China         | Chi        | hin
 India         | Ind        | ndi
 United States | Uni        | nit
(3 rows)
```

`TRIM` removes spaces (or other characters) from the ends of a text, and  
`REPLACE` replaces one text with another:  

```sql
SELECT
    TRIM('   hello   ') AS trimmed,
    TRIM(BOTH '.' FROM '...falcon...') AS dots_removed,
    REPLACE('United States', 'United', 'U.') AS replaced;
```

```
 trimmed | dots_removed | replaced  
---------+--------------+-----------
 hello   | falcon       | U. States
(1 row)
```

The `||` operator joins texts together:  

```sql
SELECT name || ' (' || capital || ')' AS country_and_capital FROM countries LIMIT 3;
```

```
    country_and_capital     
----------------------------
 China (Beijing)
 India (New Delhi)
 United States (Washington)
(3 rows)
```

Be careful with `NULL` here: joining anything with `NULL` gives `NULL`. Look at  
the empty last row, which is Nauru:  

```sql
SELECT name || ' - ' || capital FROM countries WHERE continent = 'Oceania';
```

```
         ?column?         
--------------------------
 Australia - Canberra
 New Zealand - Wellington
 
(3 rows)
```

`COALESCE` replaces `NULL` with a value of your choice:  

```sql
SELECT name, COALESCE(capital, 'no official capital') AS capital
FROM countries
WHERE continent = 'Oceania';
```

```
    name     |       capital       
-------------+---------------------
 Australia   | Canberra
 New Zealand | Wellington
 Nauru       | no official capital
(3 rows)
```

### Date functions  

`CURRENT_DATE` is today's date and `NOW()` is the current date and time. Your  
output will of course show a different date.  

```sql
SELECT CURRENT_DATE, NOW();
```

```
 current_date |              now              
--------------+-------------------------------
 2026-12-16   | 2026-12-16 12:32:32.242517+00
(1 row)
```

`EXTRACT` takes one part out of a date:  

```sql
SELECT EXTRACT(YEAR FROM CURRENT_DATE) AS year, EXTRACT(MONTH FROM CURRENT_DATE) AS month;
```

```
 year | month 
------+-------
 2026 |    12
(1 row)
```

A date value is written as `DATE 'YYYY-MM-DD'`. You can add days to a date, and  
subtracting two dates gives the number of days between them:  

```sql
SELECT
    DATE '2000-01-01' + 30 AS plus_30_days,
    DATE '2026-12-16' - DATE '2000-01-01' AS days_between;
```

```
 plus_30_days | days_between 
--------------+--------------
 2000-01-31   |         9846
(1 row)
```

`AGE` calculates the time between two dates, which is handy for computing a  
person's age from their date of birth:  

```sql
SELECT
    AGE(DATE '2026-12-16', DATE '1990-05-20') AS age,
    EXTRACT(YEAR FROM AGE(DATE '2026-12-16', DATE '1990-05-20')) AS years;
```

```
           age           | years 
-------------------------+-------
 36 years 6 mons 27 days |    36
(1 row)
```

In a real table you would write `AGE(CURRENT_DATE, date_of_birth)`.  

## Aggregate functions: COUNT, SUM, AVG, MIN, MAX  

So far each row of the result was one country. **Aggregate functions** take  
many rows and return a single value, for example a count or a total.  

How many countries are in the table?  

```sql
SELECT COUNT(*) FROM countries;
```

```
 count 
-------
    32
(1 row)
```

`COUNT(*)` counts rows. `COUNT(column)` counts only the rows where that column  
is not `NULL`. Nauru has no capital, so the second count is one smaller:  

```sql
SELECT COUNT(*) AS total_rows, COUNT(capital) AS with_capital FROM countries;
```

```
 total_rows | with_capital 
------------+--------------
         32 |           31
(1 row)
```

`SUM`, `AVG`, `MIN` and `MAX` work on numbers:  

```sql
SELECT
    SUM(population) AS total,
    ROUND(AVG(population)) AS average,
    MIN(population) AS smallest,
    MAX(population) AS largest
FROM countries;
```

```
   total    |  average  | smallest |  largest   
------------+-----------+----------+------------
 5924712700 | 185147272 |    12700 | 1441000000
(1 row)
```

Aggregates work together with `WHERE`. The rows are filtered first, then the  
remaining rows are counted or summed. Total population of the European  
countries in our table:  

```sql
SELECT SUM(population) AS europe_population FROM countries WHERE continent = 'Europe';
```

```
 europe_population 
-------------------
         519700000
(1 row)
```

> **Common mistake:** `SELECT name, MAX(population) FROM countries;` fails with  
> the error *column "countries.name" must appear in the GROUP BY clause*.  
> `MAX` returns one value for the whole table, but `name` has 32 values, and  
> the database does not know which one to show. To get the largest country, use  
> `ORDER BY population DESC LIMIT 1` instead.  

### DISTINCT: unique values  

`DISTINCT` removes duplicate rows from the result. Which continents appear in  
the table?  

```sql
SELECT DISTINCT continent FROM countries ORDER BY continent;
```

```
   continent   
---------------
 Africa
 Asia
 Europe
 North America
 Oceania
 South America
(6 rows)
```

`COUNT(DISTINCT column)` counts the unique values:  

```sql
SELECT COUNT(DISTINCT continent) AS continents FROM countries;
```

```
 continents 
------------
          6
(1 row)
```

## Grouping with GROUP BY  

`GROUP BY` splits the rows into groups with the same value and calculates an  
aggregate for each group separately. How many countries are on each continent?  

```sql
SELECT continent, COUNT(*) AS countries
FROM countries
GROUP BY continent
ORDER BY countries DESC, continent;
```

```
   continent   | countries 
---------------+-----------
 Asia          |        10
 Europe        |         9
 Africa        |         5
 North America |         3
 Oceania       |         3
 South America |         2
(6 rows)
```

You can think of it in two steps: first the database puts all Asian countries  
into one pile, all European countries into another pile, and so on. Then it  
runs `COUNT(*)` on each pile.  

We can use several aggregates at once:  

```sql
SELECT
    continent,
    COUNT(*) AS countries,
    SUM(population) AS total_population,
    MAX(population) AS largest
FROM countries
GROUP BY continent
ORDER BY total_population DESC;
```

```
   continent   | countries | total_population |  largest   
---------------+-----------+------------------+------------
 Asia          |        10 |       4023000000 | 1441000000
 Africa        |         5 |        584100000 |  227000000
 Europe        |         9 |        519700000 |  144000000
 North America |         3 |        504100000 |  335000000
 South America |         2 |        262000000 |  216000000
 Oceania       |         3 |         31812700 |   26600000
(6 rows)
```

The rule from the common mistake above still applies: every column in `SELECT`  
must either be in `GROUP BY` or be inside an aggregate function.  

`STRING_AGG` is an aggregate for text: it joins the values of a group into one  
text, with a separator:  

```sql
SELECT continent, STRING_AGG(name, ', ' ORDER BY name) AS country_list
FROM countries
GROUP BY continent
ORDER BY continent;
```

```
   continent   |                                          country_list                                           
---------------+-------------------------------------------------------------------------------------------------
 Africa        | Egypt, Ethiopia, Kenya, Nigeria, South Africa
 Asia          | Bangladesh, China, India, Indonesia, Japan, Pakistan, Philippines, South Korea, Turkey, Vietnam
 Europe        | France, Germany, Italy, Norway, Poland, Russia, Slovakia, Spain, United Kingdom
 North America | Canada, Mexico, United States
 Oceania       | Australia, Nauru, New Zealand
 South America | Argentina, Brazil
(6 rows)
```

### HAVING: filter groups  

`WHERE` filters rows **before** grouping. To filter the groups themselves, by  
the result of an aggregate, use `HAVING`. Continents with at least 5 countries  
in our table:  

```sql
SELECT continent, COUNT(*) AS countries
FROM countries
GROUP BY continent
HAVING COUNT(*) >= 5
ORDER BY countries DESC;
```

```
 continent | countries 
-----------+-----------
 Asia      |        10
 Europe    |         9
 Africa    |         5
(3 rows)
```

`WHERE` and `HAVING` can appear in the same query. This one takes only countries  
with more than 50 million people, groups them by continent, and keeps the  
continents where these countries have more than 500 million people together:  

```sql
SELECT continent, SUM(population) AS total_population
FROM countries
WHERE population > 50000000
GROUP BY continent
HAVING SUM(population) > 500000000
ORDER BY total_population DESC;
```

```
 continent | total_population 
-----------+------------------
 Asia      |       4023000000
 Africa    |        584100000
(2 rows)
```

### FILTER: count only some rows  

PostgreSQL lets you add `FILTER (WHERE ...)` to an aggregate. Then the aggregate  
uses only the rows that meet the condition. This way we can calculate several  
different counts in one query:  

```sql
SELECT
    COUNT(*) AS all_countries,
    COUNT(*) FILTER (WHERE eu_member) AS eu_countries,
    COUNT(*) FILTER (WHERE population > 100000000) AS over_100_million
FROM countries;
```

```
 all_countries | eu_countries | over_100_million 
---------------+--------------+------------------
            32 |            6 |               15
(1 row)
```

It works with `GROUP BY` too:  

```sql
SELECT
    continent,
    COUNT(*) AS total,
    COUNT(*) FILTER (WHERE population > 100000000) AS over_100m
FROM countries
GROUP BY continent
ORDER BY continent;
```

```
   continent   | total | over_100m 
---------------+-------+-----------
 Africa        |     5 |         3
 Asia          |    10 |         8
 Europe        |     9 |         1
 North America |     3 |         2
 Oceania       |     3 |         0
 South America |     2 |         1
(6 rows)
```

## CASE: if-then logic  

`CASE` returns different values depending on conditions, like `if/elif/else`  
in Python. The conditions are checked from top to bottom, and the first one  
that is true wins. `ELSE` is used when no condition is true.  

```sql
SELECT
    name,
    population,
    CASE
        WHEN population >= 1000000000 THEN 'huge'
        WHEN population >= 100000000  THEN 'large'
        WHEN population >= 10000000   THEN 'medium'
        ELSE 'small'
    END AS size
FROM countries
WHERE continent = 'Europe'
ORDER BY population DESC;
```

```
      name      | population |  size  
----------------+------------+--------
 Russia         |  144000000 | large
 Germany        |   84000000 | medium
 France         |   68400000 | medium
 United Kingdom |   68300000 | medium
 Italy          |   58900000 | medium
 Spain          |   48600000 | medium
 Poland         |   36600000 | medium
 Norway         |    5500000 | small
 Slovakia       |    5400000 | small
(9 rows)
```

Because the conditions are checked in order, we do not need to write  
`BETWEEN 100000000 AND 999999999` for `'large'`: countries over a billion were  
already caught by the first line.  

`CASE` can also turn `true`/`false` into friendlier text:  

```sql
SELECT name, CASE WHEN eu_member THEN 'yes' ELSE 'no' END AS in_eu
FROM countries
WHERE continent = 'Europe'
ORDER BY name;
```

```
      name      | in_eu 
----------------+-------
 France         | yes
 Germany        | yes
 Italy          | yes
 Norway         | no
 Poland         | yes
 Russia         | no
 Slovakia       | yes
 Spain          | yes
 United Kingdom | no
(9 rows)
```

### Grouping by a CASE expression  

We can group by the new column created by `CASE`. How many countries fall into  
each size category?  

```sql
SELECT
    CASE
        WHEN population >= 1000000000 THEN 'huge'
        WHEN population >= 100000000  THEN 'large'
        WHEN population >= 10000000   THEN 'medium'
        ELSE 'small'
    END AS size,
    COUNT(*) AS countries
FROM countries
GROUP BY size
ORDER BY countries DESC, size;
```

```
  size  | countries 
--------+-----------
 large  |        13
 medium |        13
 small  |         4
 huge   |         2
(4 rows)
```

## Changing data: INSERT, UPDATE, DELETE  

Now we change the data in the table. Remember that you can always restore the  
original data by loading `data/countries.sql` again.  

### INSERT: add rows  

`INSERT INTO` adds a new row. We list the columns and then their values in the  
same order. We do not give an `id`: PostgreSQL generates it automatically,  
because the column is of type `SERIAL`. We also skip `eu_member`, which gets  
its default value `false`.  

```sql
INSERT INTO countries (name, continent, capital, population, area_km2)
VALUES ('Iceland', 'Europe', 'Reykjavik', 390000, 103000);
```

```
INSERT 0 1
```

The message says that 1 row was inserted. Let us check it:  

```sql
SELECT * FROM countries WHERE name = 'Iceland';
```

```
 id |  name   | continent |  capital  | population | area_km2 | eu_member 
----+---------+-----------+-----------+------------+----------+-----------
 33 | Iceland | Europe    | Reykjavik |     390000 |   103000 | f
(1 row)
```

One `INSERT` can add several rows. Separate them with commas:  

```sql
INSERT INTO countries (name, continent, capital, population, area_km2, eu_member)
VALUES
    ('Austria', 'Europe', 'Vienna', 9100000, 84000, TRUE),
    ('Czechia', 'Europe', 'Prague', 10900000, 79000, TRUE);
```

```
INSERT 0 2
```

The table does not allow two countries with the same name (we will see why in  
the section about constraints). If we try to insert Slovakia again, PostgreSQL  
refuses:  

```sql
INSERT INTO countries (name, continent, capital, population, area_km2)
VALUES ('Slovakia', 'Europe', 'Bratislava', 5400000, 49000);
```

```
ERROR:  duplicate key value violates unique constraint "countries_name_key"
DETAIL:  Key (name)=(Slovakia) already exists.
```

### UPDATE: change existing rows  

`UPDATE` changes values in rows that match the `WHERE` condition:  

```sql
UPDATE countries SET population = 400000 WHERE name = 'Iceland';
```

```
UPDATE 1
```

You can change several columns at once. Nauru's government sits in the  
district of Yaren, so let us fill in the missing capital:  

```sql
UPDATE countries SET capital = 'Yaren', population = 12800 WHERE name = 'Nauru';
```

```
UPDATE 1
```

```sql
SELECT name, capital, population FROM countries WHERE name IN ('Iceland', 'Nauru');
```

```
  name   |  capital  | population 
---------+-----------+------------
 Nauru   | Yaren     |      12800
 Iceland | Reykjavik |     400000
(2 rows)
```

> **Warning:** An `UPDATE` without `WHERE` changes **every row** in the table.  
> `UPDATE countries SET population = 0;` would set the population of all  
> countries to zero. Always check your `WHERE` condition first, for example by  
> running a `SELECT` with the same condition.  

### DELETE: remove rows  

`DELETE` removes the rows that match the `WHERE` condition:  

```sql
DELETE FROM countries WHERE name = 'Iceland';
```

```
DELETE 1
```

```sql
DELETE FROM countries WHERE name IN ('Austria', 'Czechia');
```

```
DELETE 2
```

The same warning applies: `DELETE FROM countries;` without `WHERE` deletes  
**all rows**.  

### Transactions: a safety net  

A **transaction** groups statements together. Start it with `BEGIN`. Until you  
finish it, you can undo all changes with `ROLLBACK`, or keep them with  
`COMMIT`. This is a safe way to try a risky statement:  

```sql
BEGIN;
DELETE FROM countries;            -- oops, no WHERE!
SELECT COUNT(*) FROM countries;   -- shows 0
ROLLBACK;                         -- undo everything since BEGIN
SELECT COUNT(*) FROM countries;   -- shows 32 again
```

```
BEGIN
DELETE 32
 count 
-------
     0
(1 row)

ROLLBACK
 count 
-------
    32
(1 row)
```

## Creating and changing tables  

The statements so far worked with the **data** in a table. Now we look at  
statements that create and change the **structure** of tables. We practise on a  
new table, so `countries` stays untouched.  

### CREATE TABLE  

`CREATE TABLE` defines a new table: its name, its columns, and the data type of  
each column.  

```sql
CREATE TABLE cities (
    id         SERIAL PRIMARY KEY,
    name       VARCHAR(100) NOT NULL,
    country    VARCHAR(100) NOT NULL,
    population INTEGER CHECK (population > 0)
);
```

```
CREATE TABLE
```

Common data types:  

| type           | what it stores                              |  
|----------------|---------------------------------------------|  
| `INTEGER`      | whole numbers up to about 2 billion         |  
| `BIGINT`       | very large whole numbers                    |  
| `NUMERIC(p,s)` | exact decimal numbers, for example money    |  
| `VARCHAR(n)`   | text up to `n` characters                   |  
| `TEXT`         | text of any length                          |  
| `BOOLEAN`      | `true` or `false`                           |  
| `DATE`         | a date such as `2026-12-16`                 |  
| `SERIAL`       | an integer that numbers new rows by itself  |  

The words after the data type are **constraints**, rules that the data must  
follow. The database refuses any change that breaks them.  

| constraint    | rule                                                         |  
|---------------|--------------------------------------------------------------|  
| `PRIMARY KEY` | the value identifies the row: it must be unique and not `NULL` |  
| `NOT NULL`    | the column must always have a value                          |  
| `UNIQUE`      | no two rows may have the same value                          |  
| `CHECK (...)` | the value must meet a condition                              |  
| `DEFAULT x`   | value used when an `INSERT` does not give one                |  

Our `countries` table has `name ... NOT NULL UNIQUE`, which is why inserting  
Slovakia a second time failed earlier.  

Let us add some cities:  

```sql
INSERT INTO cities (name, country, population)
VALUES
    ('Bratislava', 'Slovakia', 475000),
    ('Kosice', 'Slovakia', 229000),
    ('Vienna', 'Austria', 2000000),
    ('Prague', 'Czechia', 1380000);
```

```
INSERT 0 4
```

The constraints protect the table from bad data. A negative population breaks  
the `CHECK` constraint:  

```sql
INSERT INTO cities (name, country, population) VALUES ('Atlantis', 'Nowhere', -5);
```

```
ERROR:  new row for relation "cities" violates check constraint "cities_population_check"
DETAIL:  Failing row contains (5, Atlantis, Nowhere, -5).
```

A missing name breaks the `NOT NULL` constraint:  

```sql
INSERT INTO cities (country, population) VALUES ('Slovakia', 100);
```

```
ERROR:  null value in column "name" of relation "cities" violates not-null constraint
DETAIL:  Failing row contains (6, null, Slovakia, 100).
```

### ALTER TABLE  

`ALTER TABLE` changes an existing table. Add a new column:  

```sql
ALTER TABLE cities ADD COLUMN is_capital BOOLEAN DEFAULT FALSE;
UPDATE cities SET is_capital = TRUE WHERE name IN ('Bratislava', 'Vienna', 'Prague');
SELECT * FROM cities ORDER BY id;
```

```
ALTER TABLE
UPDATE 3
 id |    name    | country  | population | is_capital 
----+------------+----------+------------+------------
  1 | Bratislava | Slovakia |     475000 | t
  2 | Kosice     | Slovakia |     229000 | f
  3 | Vienna     | Austria  |    2000000 | t
  4 | Prague     | Czechia  |    1380000 | t
(4 rows)
```

Rename a column:  

```sql
ALTER TABLE cities RENAME COLUMN name TO city_name;
```

From now on the column is called `city_name`, and queries that use `name` on  
this table fail.  

Add and remove a constraint:  

```sql
ALTER TABLE cities ADD CONSTRAINT unique_city UNIQUE (city_name);
ALTER TABLE cities DROP CONSTRAINT unique_city;
```

Remove a column:  

```sql
ALTER TABLE cities DROP COLUMN is_capital;
```

Rename the whole table:  

```sql
ALTER TABLE cities RENAME TO towns;
```

### TRUNCATE and DROP TABLE  

`TRUNCATE` quickly deletes all rows but keeps the empty table. It does the same  
job as `DELETE` without `WHERE`, but it is faster on big tables.  

```sql
TRUNCATE towns;
SELECT COUNT(*) FROM towns;
```

```
TRUNCATE TABLE
 count 
-------
     0
(1 row)
```

`DROP TABLE` deletes the whole table, its structure and its data. There is no  
undo (outside a transaction), so be careful.  

```sql
DROP TABLE towns;
```

If the table might not exist, add `IF EXISTS`. Then PostgreSQL shows a notice  
instead of an error:  

```sql
DROP TABLE IF EXISTS towns;
```

```
NOTICE:  table "towns" does not exist, skipping
DROP TABLE
```

## DDL and DML  

Now that you have used both kinds of statements, here are their official names:  

- **DML (Data Manipulation Language)** works with the data inside tables:  
  `SELECT`, `INSERT`, `UPDATE`, `DELETE`. (PostgreSQL 15 and newer also has  
  `MERGE`, which inserts or updates rows in one statement.)  
- **DDL (Data Definition Language)** defines the structure of the database:  
  `CREATE`, `ALTER`, `DROP`, `TRUNCATE`. Renaming is done with  
  `ALTER ... RENAME`.  

| I want to ...                    | statement      | kind |  
|----------------------------------|----------------|------|  
| read data                        | `SELECT`       | DML  |  
| add rows                         | `INSERT`       | DML  |  
| change values in rows            | `UPDATE`       | DML  |  
| remove some rows                 | `DELETE`       | DML  |  
| remove all rows, keep the table  | `TRUNCATE`     | DDL  |  
| create a table                   | `CREATE TABLE` | DDL  |  
| add/rename/drop a column         | `ALTER TABLE`  | DDL  |  
| delete the whole table           | `DROP TABLE`   | DDL  |  

## Cheat sheet: the order of clauses  

The parts of a `SELECT` statement must be written in this order. Each part is  
optional except `SELECT`.  

```sql
SELECT   columns, expressions, aggregates
FROM     table
WHERE    condition on rows
GROUP BY columns
HAVING   condition on groups
ORDER BY columns
LIMIT    n OFFSET m;
```

The database does not process them in the written order. It works roughly like  
this:  

1. `FROM`: take the table  
2. `WHERE`: keep only the matching rows  
3. `GROUP BY`: put the rows into groups  
4. `HAVING`: keep only the matching groups  
5. `SELECT`: calculate the output columns  
6. `ORDER BY`: sort the result  
7. `LIMIT` / `OFFSET`: cut the result  

This explains some rules you met in this guide: `WHERE` cannot use aggregates  
(groups do not exist yet at step 2), but `ORDER BY` can use a name created with  
`AS` (the columns already exist at step 6).  

## Exercises  

Load a fresh copy of `data/countries.sql` and try to write these queries  
yourself. Click on a task to see one possible solution.  

<details>
<summary>1. Show the names and capitals of all African countries, sorted by name.</summary>

```sql
SELECT name, capital
FROM countries
WHERE continent = 'Africa'
ORDER BY name;
```

```
     name     |   capital   
--------------+-------------
 Egypt        | Cairo
 Ethiopia     | Addis Ababa
 Kenya        | Nairobi
 Nigeria      | Abuja
 South Africa | Pretoria
(5 rows)
```

</details>

<details>
<summary>2. Which countries have an area larger than 5 million km²? Largest first.</summary>

```sql
SELECT name, area_km2
FROM countries
WHERE area_km2 > 5000000
ORDER BY area_km2 DESC;
```

```
     name      | area_km2 
---------------+----------
 Russia        | 17098000
 Canada        |  9985000
 United States |  9834000
 China         |  9597000
 Brazil        |  8516000
 Australia     |  7692000
(6 rows)
```

</details>

<details>
<summary>3. How many EU member countries are in the table, and what is their total population?</summary>

```sql
SELECT COUNT(*) AS eu_countries, SUM(population) AS eu_population
FROM countries
WHERE eu_member;
```

```
 eu_countries | eu_population 
--------------+---------------
            6 |     301900000
(1 row)
```

</details>

<details>
<summary>4. Find the three most densely populated European countries.</summary>

```sql
SELECT name, population / area_km2 AS density
FROM countries
WHERE continent = 'Europe'
ORDER BY density DESC
LIMIT 3;
```

```
      name      | density 
----------------+---------
 United Kingdom |     279
 Germany        |     235
 Italy          |     195
(3 rows)
```

</details>

<details>
<summary>5. Show the average population in millions (one decimal place) for each continent that has at least 3 countries in the table.</summary>

```sql
SELECT continent, ROUND(AVG(population) / 1000000.0, 1) AS avg_millions
FROM countries
GROUP BY continent
HAVING COUNT(*) >= 3
ORDER BY avg_millions DESC;
```

```
   continent   | avg_millions 
---------------+--------------
 Asia          |        402.3
 North America |        168.0
 Africa        |        116.8
 Europe        |         57.7
 Oceania       |         10.6
(5 rows)
```

</details>

<details>
<summary>6. List the countries whose name has more than one word (contains a space).</summary>

```sql
SELECT name FROM countries WHERE name LIKE '% %' ORDER BY name;
```

```
      name      
----------------
 New Zealand
 South Africa
 South Korea
 United Kingdom
 United States
(5 rows)
```

</details>

<details>
<summary>7. For each continent, count the countries with fewer than 50 million people and the countries with 50 million or more.</summary>

```sql
SELECT
    continent,
    COUNT(*) FILTER (WHERE population < 50000000) AS under_50m,
    COUNT(*) FILTER (WHERE population >= 50000000) AS at_least_50m
FROM countries
GROUP BY continent
ORDER BY continent;
```

```
   continent   | under_50m | at_least_50m 
---------------+-----------+--------------
 Africa        |         0 |            5
 Asia          |         0 |           10
 Europe        |         4 |            5
 North America |         1 |            2
 Oceania       |         3 |            0
 South America |         1 |            1
(6 rows)
```

</details>

<details>
<summary>8. Add Portugal (Europe, capital Lisbon, 10,500,000 people, 92,000 km², EU member), change its population to 10,600,000, and then delete it again.</summary>

```sql
INSERT INTO countries (name, continent, capital, population, area_km2, eu_member)
VALUES ('Portugal', 'Europe', 'Lisbon', 10500000, 92000, TRUE);

UPDATE countries SET population = 10600000 WHERE name = 'Portugal';

DELETE FROM countries WHERE name = 'Portugal';
```

```
INSERT 0 1
UPDATE 1
DELETE 1
```

</details>
