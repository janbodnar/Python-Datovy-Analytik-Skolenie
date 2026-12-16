# Joins: combining tables in a query  

In [sql-relations.md](sql-relations.md) we split data into several related  
tables: books point to their genre, loans point to a member and a book, and so  
on. To answer questions such as *"Which genre is each book?"* or *"Who has  
borrowed which book?"*, we need to combine the tables again in a query. This  
is what a **join** does.  

This guide is for beginners. We use the same small library database as the  
relations guide, look at small tables in full, and draw a picture for each  
kind of join, so you can see exactly which rows end up in the result. Every  
query is followed by its result.  

## Setup: load the sample data  

Load [data/library.sql](data/library.sql) into a database, for example  
`testdb`:  

```bash
psql -d testdb -f data/library.sql
```

Most examples use only two tables, `books` and `genres`. Here they are in full:  

```sql
SELECT * FROM books;
```

```
 id |            title             | year | genre_id 
----+------------------------------+------+----------
  1 | 1984                         | 1949 |        3
  2 | Pride and Prejudice          | 1813 |        4
  3 | Murder on the Orient Express | 1934 |        1
  4 | The Hobbit                   | 1937 |        2
  5 | Good Omens                   | 1990 |        2
  6 | Emma                         | 1815 |        4
  7 | The Murder of Roger Ackroyd  | 1926 |        1
  8 | Dune                         | 1965 |        3
  9 | Animal Farm                  | 1945 |         
(9 rows)
```

```sql
SELECT * FROM genres;
```

```
 id |      name       
----+-----------------
  1 | Crime
  2 | Fantasy
  3 | Science fiction
  4 | Romance
  5 | Poetry
(5 rows)
```

The column `books.genre_id` points to `genres.id`. Notice two special rows:  

- *Animal Farm* has no genre (`genre_id` is `NULL`).  
- *Poetry* is a genre without any books.  

These two rows are what makes the different kinds of joins give different  
results.  

## INNER JOIN  

An **inner join** combines each row of the first table with the matching rows  
of the second table. The condition after `ON` says which rows match: here, a  
book matches a genre when `books.genre_id = genres.id`.  

```sql
SELECT books.title, genres.name
FROM books
INNER JOIN genres ON books.genre_id = genres.id;
```

```
            title             |      name       
------------------------------+-----------------
 1984                         | Science fiction
 Pride and Prejudice          | Romance
 Murder on the Orient Express | Crime
 The Hobbit                   | Fantasy
 Good Omens                   | Fantasy
 Emma                         | Romance
 The Murder of Roger Ackroyd  | Crime
 Dune                         | Science fiction
(8 rows)
```

The picture shows what happened. Every line is one match, and every match  
becomes one row of the result:  

![INNER JOIN of books and genres](images/sql/join-inner.svg)  

Rows **without a match are left out**: *Animal Farm* has no genre, and *Poetry*  
has no books, so neither appears in the result.  

`INNER JOIN` is the default kind of join, so you can simply write `JOIN`. Both  
mean the same thing.  

### Table aliases  

Writing full table names gets long. An **alias** is a short name for a table,  
given in the `FROM` and `JOIN` part. The word `AS` is optional:  

```sql
SELECT b.title, g.name AS genre
FROM books AS b
JOIN genres AS g ON b.genre_id = g.id
ORDER BY g.name, b.title;
```

```
            title             |      genre      
------------------------------+-----------------
 Murder on the Orient Express | Crime
 The Murder of Roger Ackroyd  | Crime
 Good Omens                   | Fantasy
 The Hobbit                   | Fantasy
 Emma                         | Romance
 Pride and Prejudice          | Romance
 1984                         | Science fiction
 Dune                         | Science fiction
(8 rows)
```

From now on we use the aliases `b` for books and `g` for genres.  

### Ambiguous column names  

Both tables have a column called `id`. If we do not say which one we mean,  
PostgreSQL refuses the query:  

```sql
SELECT id, title, name FROM books JOIN genres ON books.genre_id = genres.id;
```

```
ERROR:  column reference "id" is ambiguous
LINE 1: SELECT id, title, name FROM books JOIN genres ON books.genre...
               ^
```

Write `b.id` or `g.id` instead. A good habit is to put the table name or alias  
before **every** column in a join, even when it is not required. The query is  
then easier to read.  

### Joins with WHERE and ORDER BY  

A join creates a combined table, and the rest of the query works with it as  
usual. Books written before 1940, with their genre:  

```sql
SELECT b.title, b.year, g.name AS genre
FROM books b
JOIN genres g ON b.genre_id = g.id
WHERE b.year < 1940
ORDER BY b.year;
```

```
            title             | year |  genre  
------------------------------+------+---------
 Pride and Prejudice          | 1813 | Romance
 Emma                         | 1815 | Romance
 The Murder of Roger Ackroyd  | 1926 | Crime
 Murder on the Orient Express | 1934 | Crime
 The Hobbit                   | 1937 | Fantasy
(5 rows)
```

## Joining three or more tables  

Books and authors are connected through the junction table `book_authors` (see  
[many-to-many](sql-relations.md#many-to-many)). To get titles with author  
names, we join three tables. Each `JOIN` adds one more table to the result:  

```sql
SELECT b.title, a.name AS author
FROM books b
JOIN book_authors ba ON b.id = ba.book_id
JOIN authors a ON ba.author_id = a.id
ORDER BY b.title;
```

```
            title             |      author      
------------------------------+------------------
 1984                         | George Orwell
 Animal Farm                  | George Orwell
 Dune                         | Frank Herbert
 Emma                         | Jane Austen
 Good Omens                   | Terry Pratchett
 Good Omens                   | Neil Gaiman
 Murder on the Orient Express | Agatha Christie
 Pride and Prejudice          | Jane Austen
 The Hobbit                   | J. R. R. Tolkien
 The Murder of Roger Ackroyd  | Agatha Christie
(10 rows)
```

*Good Omens* appears twice, once for each author. A join produces one row for  
every match, so rows can be repeated.  

We can go further. Which books did Lucia borrow, and who wrote them? This joins  
five tables:  

```sql
SELECT m.name AS member, b.title, a.name AS author, l.loan_date
FROM loans l
JOIN members m ON l.member_id = m.id
JOIN books b ON l.book_id = b.id
JOIN book_authors ba ON b.id = ba.book_id
JOIN authors a ON ba.author_id = a.id
WHERE m.name = 'Lucia Kovacova'
ORDER BY l.loan_date;
```

```
     member     |            title             |     author      | loan_date  
----------------+------------------------------+-----------------+------------
 Lucia Kovacova | Murder on the Orient Express | Agatha Christie | 2026-10-12
 Lucia Kovacova | Good Omens                   | Terry Pratchett | 2026-11-03
 Lucia Kovacova | Good Omens                   | Neil Gaiman     | 2026-11-03
(3 rows)
```

## LEFT JOIN  

A **left join** keeps **all rows of the left table** (the one after `FROM`),  
even those without a match. Where there is no match, the columns of the right  
table are filled with `NULL`.  

```sql
SELECT b.title, g.name AS genre
FROM books b
LEFT JOIN genres g ON b.genre_id = g.id
ORDER BY b.id;
```

```
            title             |      genre      
------------------------------+-----------------
 1984                         | Science fiction
 Pride and Prejudice          | Romance
 Murder on the Orient Express | Crime
 The Hobbit                   | Fantasy
 Good Omens                   | Fantasy
 Emma                         | Romance
 The Murder of Roger Ackroyd  | Crime
 Dune                         | Science fiction
 Animal Farm                  | 
(9 rows)
```

![LEFT JOIN of books and genres](images/sql/join-left.svg)  

Now *Animal Farm* is in the result, with an empty (`NULL`) genre. *Poetry* is  
still missing, because it is in the right table.  

`LEFT JOIN` is very useful when you want "all X, and their Y if they have  
any". For example, all members and their loans, including members who have not  
borrowed anything:  

```sql
SELECT m.name, l.loan_date
FROM members m
LEFT JOIN loans l ON m.id = l.member_id
ORDER BY m.id, l.loan_date;
```

```
      name      | loan_date  
----------------+------------
 Anna Novak     | 2026-09-01
 Anna Novak     | 2026-10-05
 Anna Novak     | 2026-12-01
 Peter Horvath  | 2026-10-10
 Peter Horvath  | 2026-11-15
 Lucia Kovacova | 2026-10-12
 Lucia Kovacova | 2026-11-03
 Martin Toth    | 2026-11-05
 Martin Toth    | 2026-12-03
 Eva Mala       | 2026-11-20
 Tomas Varga    | 
(11 rows)
```

`LEFT JOIN` can also be written as `LEFT OUTER JOIN`. The word `OUTER` changes  
nothing.  

### Finding rows without a match  

A common question is *"Which rows have no partner?"*, for example members who  
have never borrowed a book. We do a `LEFT JOIN` and keep only the rows where  
the right side is `NULL`:  

```sql
SELECT m.name
FROM members m
LEFT JOIN loans l ON m.id = l.member_id
WHERE l.id IS NULL;
```

```
    name     
-------------
 Tomas Varga
(1 row)
```

![LEFT JOIN with WHERE IS NULL](images/sql/join-anti.svg)  

The picture uses the books and genres again: after the `LEFT JOIN`, only  
*Animal Farm* has `NULL` on the genre side, so only it passes the `WHERE`.  

In the `WHERE` condition, use a column that can never be `NULL` in a real  
match, such as the primary key `id` of the right table.  

The same pattern finds books that were never borrowed:  

```sql
SELECT b.title
FROM books b
LEFT JOIN loans l ON b.id = l.book_id
WHERE l.id IS NULL;
```

```
    title    
-------------
 Animal Farm
(1 row)
```

## RIGHT JOIN  

A **right join** is the mirror image: it keeps **all rows of the right table**  
(the one after `JOIN`).  

```sql
SELECT b.title, g.name AS genre
FROM books b
RIGHT JOIN genres g ON b.genre_id = g.id
ORDER BY g.id, b.id;
```

```
            title             |      genre      
------------------------------+-----------------
 Murder on the Orient Express | Crime
 The Murder of Roger Ackroyd  | Crime
 The Hobbit                   | Fantasy
 Good Omens                   | Fantasy
 1984                         | Science fiction
 Dune                         | Science fiction
 Pride and Prejudice          | Romance
 Emma                         | Romance
                              | Poetry
(9 rows)
```

![RIGHT JOIN of books and genres](images/sql/join-right.svg)  

Now *Poetry* is in the result with an empty title, and *Animal Farm* is  
missing.  

A right join can always be rewritten as a left join by swapping the tables.  
This query gives exactly the same result:  

```sql
SELECT b.title, g.name AS genre
FROM genres g
LEFT JOIN books b ON b.genre_id = g.id
ORDER BY g.id, b.id;
```

```
            title             |      genre      
------------------------------+-----------------
 Murder on the Orient Express | Crime
 The Murder of Roger Ackroyd  | Crime
 The Hobbit                   | Fantasy
 Good Omens                   | Fantasy
 1984                         | Science fiction
 Dune                         | Science fiction
 Pride and Prejudice          | Romance
 Emma                         | Romance
                              | Poetry
(9 rows)
```

In practice, most people use only `LEFT JOIN` and put the table whose rows they  
want to keep first. Queries are easier to read that way.  

## FULL JOIN  

A **full join** keeps **all rows from both tables**. Rows with a match are  
combined; rows without a match get `NULL` on the other side.  

```sql
SELECT b.title, g.name AS genre
FROM books b
FULL JOIN genres g ON b.genre_id = g.id
ORDER BY g.id, b.id;
```

```
            title             |      genre      
------------------------------+-----------------
 Murder on the Orient Express | Crime
 The Murder of Roger Ackroyd  | Crime
 The Hobbit                   | Fantasy
 Good Omens                   | Fantasy
 1984                         | Science fiction
 Dune                         | Science fiction
 Pride and Prejudice          | Romance
 Emma                         | Romance
                              | Poetry
 Animal Farm                  | 
(10 rows)
```

![FULL JOIN of books and genres](images/sql/join-full.svg)  

Both *Poetry* and *Animal Farm* are now in the result. A full join is handy for  
checking data: which rows on either side have no partner?  

```sql
SELECT b.title, g.name AS genre
FROM books b
FULL JOIN genres g ON b.genre_id = g.id
WHERE b.id IS NULL OR g.id IS NULL;
```

```
    title    | genre  
-------------+--------
 Animal Farm | 
             | Poetry
(2 rows)
```

`FULL JOIN` can also be written as `FULL OUTER JOIN`.  

## Joins and GROUP BY  

Joins and aggregate functions work well together. How many books does each  
genre have?  

```sql
SELECT g.name AS genre, COUNT(*) AS books
FROM genres g
JOIN books b ON b.genre_id = g.id
GROUP BY g.name
ORDER BY books DESC, genre;
```

```
      genre      | books 
-----------------+-------
 Crime           |     2
 Fantasy         |     2
 Romance         |     2
 Science fiction |     2
(4 rows)
```

*Poetry* is missing, because an inner join drops genres without books. To  
include it with 0, we need a `LEFT JOIN`, but then there is a trap:  

```sql
SELECT g.name AS genre, COUNT(*) AS wrong_count, COUNT(b.id) AS books
FROM genres g
LEFT JOIN books b ON b.genre_id = g.id
GROUP BY g.name
ORDER BY books DESC, genre;
```

```
      genre      | wrong_count | books 
-----------------+-------------+-------
 Crime           |           2 |     2
 Fantasy         |           2 |     2
 Romance         |           2 |     2
 Science fiction |           2 |     2
 Poetry          |           1 |     0
(5 rows)
```

`COUNT(*)` says Poetry has 1 book. The left join created one row for Poetry,  
with `NULL` in all book columns, and `COUNT(*)` counts rows. `COUNT(b.id)`  
counts only values that are not `NULL`, so it gives the correct 0.  

![COUNT(*) versus COUNT(column) after a LEFT JOIN](images/sql/count-trap.svg)  

**Rule:** after a `LEFT JOIN`, count a column of the right table, ideally its  
primary key.  

The number of loans for every member, including those with none:  

```sql
SELECT m.name, COUNT(l.id) AS loans
FROM members m
LEFT JOIN loans l ON m.id = l.member_id
GROUP BY m.id, m.name
ORDER BY loans DESC, m.name;
```

```
      name      | loans 
----------------+-------
 Anna Novak     |     3
 Lucia Kovacova |     2
 Martin Toth    |     2
 Peter Horvath  |     2
 Eva Mala       |     1
 Tomas Varga    |     0
(6 rows)
```

We group by `m.id` as well as `m.name`, because two members could have the  
same name.  

### Common mistake: a condition in WHERE instead of ON  

We want to count the books each member has *not yet returned*, again including  
members with zero. A first attempt puts the condition into `WHERE`:  

```sql
SELECT m.name, COUNT(l.id) AS open_loans
FROM members m
LEFT JOIN loans l ON m.id = l.member_id
WHERE l.return_date IS NULL
GROUP BY m.id, m.name
ORDER BY m.id;
```

```
      name      | open_loans 
----------------+------------
 Anna Novak     |          1
 Peter Horvath  |          1
 Lucia Kovacova |          1
 Martin Toth    |          1
 Tomas Varga    |          0
(5 rows)
```

Eva is missing! She has one loan, which she has returned. The `WHERE` runs  
*after* the join and removes her only row, because its `return_date` is not  
`NULL`. (Tomas survives only because his row has no loan at all, so  
`return_date` is `NULL` there too.)  

The fix is to put the condition into `ON`. Then it only decides which loans  
match, and the left join still keeps every member:  

```sql
SELECT m.name, COUNT(l.id) AS open_loans
FROM members m
LEFT JOIN loans l ON m.id = l.member_id AND l.return_date IS NULL
GROUP BY m.id, m.name
ORDER BY m.id;
```

```
      name      | open_loans 
----------------+------------
 Anna Novak     |          1
 Peter Horvath  |          1
 Lucia Kovacova |          1
 Martin Toth    |          1
 Eva Mala       |          0
 Tomas Varga    |          0
(6 rows)
```

**Rule:** with a `LEFT JOIN`, conditions on the right table usually belong in  
`ON`. Conditions on the left table belong in `WHERE`. With an `INNER JOIN` it  
makes no difference.  

## SELF JOIN  

A **self join** joins a table with itself. It is used with self-referencing  
relations, where a foreign key points to the same table. In `members`, the  
column `recommended_by` holds the `id` of another member.  

We use the table twice, so each copy needs its own alias: `m` for the member  
and `r` for the member who recommended them.  

```sql
SELECT m.name AS member, r.name AS recommended_by
FROM members m
JOIN members r ON m.recommended_by = r.id
ORDER BY m.id;
```

```
     member     | recommended_by 
----------------+----------------
 Peter Horvath  | Anna Novak
 Lucia Kovacova | Anna Novak
 Martin Toth    | Peter Horvath
 Tomas Varga    | Lucia Kovacova
(4 rows)
```

![SELF JOIN of the members table](images/sql/join-self.svg)  

A self join is not a special kind of join: it is an ordinary `JOIN` or `LEFT  
JOIN`, only both tables are the same. With `LEFT JOIN` we keep the members  
nobody recommended:  

```sql
SELECT m.name AS member, r.name AS recommended_by
FROM members m
LEFT JOIN members r ON m.recommended_by = r.id
ORDER BY m.id;
```

```
     member     | recommended_by 
----------------+----------------
 Anna Novak     | 
 Peter Horvath  | Anna Novak
 Lucia Kovacova | Anna Novak
 Martin Toth    | Peter Horvath
 Eva Mala       | 
 Tomas Varga    | Lucia Kovacova
(6 rows)
```

How many new members did each member bring? Here the "recommender" copy is on  
the left:  

```sql
SELECT r.name AS member, COUNT(m.id) AS recommended
FROM members r
LEFT JOIN members m ON m.recommended_by = r.id
GROUP BY r.id, r.name
ORDER BY recommended DESC, r.id;
```

```
     member     | recommended 
----------------+-------------
 Anna Novak     |           2
 Peter Horvath  |           1
 Lucia Kovacova |           1
 Martin Toth    |           0
 Eva Mala       |           0
 Tomas Varga    |           0
(6 rows)
```

## CROSS JOIN  

A **cross join** has no `ON` condition. It combines **every row of the first  
table with every row of the second table**. With 3 rows and 2 rows, the result  
has 3 × 2 = 6 rows. This is also called the *Cartesian product*.  

Let us create two tiny tables for this example:  

```sql
CREATE TABLE sizes (size VARCHAR(5));
CREATE TABLE colors (color VARCHAR(10));
INSERT INTO sizes VALUES ('S'), ('M'), ('L');
INSERT INTO colors VALUES ('red'), ('blue');
```

```
CREATE TABLE
CREATE TABLE
INSERT 0 3
INSERT 0 2
```

All combinations of size and color, for example for a T-shirt shop:  

```sql
SELECT size, color FROM sizes CROSS JOIN colors;
```

```
 size | color 
------+-------
 S    | red
 S    | blue
 M    | red
 M    | blue
 L    | red
 L    | blue
(6 rows)
```

![CROSS JOIN of sizes and colors](images/sql/join-cross.svg)  

Be careful with cross joins on big tables: two tables with 10,000 rows each  
give 100 million rows. Remove the example tables when you are done:  

```sql
DROP TABLE sizes, colors;
```

## USING and NATURAL JOIN  

When the matching columns have **the same name** in both tables, you can write  
`USING (column)` instead of `ON`. Both `book_authors` and `loans` have a column  
`book_id`. Which authors are borrowed most often?  

```sql
SELECT a.name AS author, COUNT(l.id) AS times_borrowed
FROM authors a
JOIN book_authors ba ON a.id = ba.author_id
JOIN loans l USING (book_id)
GROUP BY a.name
ORDER BY times_borrowed DESC, author
LIMIT 3;
```

```
     author      | times_borrowed 
-----------------+----------------
 Agatha Christie |              2
 George Orwell   |              2
 Jane Austen     |              2
(3 rows)
```

`USING (book_id)` means the same as `ON ba.book_id = l.book_id`.  

A **natural join** goes one step further: it automatically joins on *all*  
columns that have the same name in both tables. That sounds convenient, but it  
is dangerous. Look at what happens with `books` and `genres`:  

```sql
SELECT title, name FROM books NATURAL JOIN genres;
```

```
            title             |      name       
------------------------------+-----------------
 1984                         | Crime
 Pride and Prejudice          | Fantasy
 Murder on the Orient Express | Science fiction
 The Hobbit                   | Romance
 Good Omens                   | Poetry
(5 rows)
```

The result is **wrong**, and there is no error message. The only column name  
the two tables share is `id`, so PostgreSQL matched `books.id` with  
`genres.id`: book 1 with genre 1, and so on. *1984* is not a crime novel.  
Avoid `NATURAL JOIN` and always write the join condition yourself.  

## Cheat sheet  

![Which rows does each join keep](images/sql/join-cheatsheet.svg)  

| join                                   | keeps                                          |  
|----------------------------------------|------------------------------------------------|  
| `JOIN` / `INNER JOIN`                  | only rows with a match in both tables          |  
| `LEFT JOIN`                            | all rows of the left table, `NULL` where no match |  
| `RIGHT JOIN`                           | all rows of the right table, `NULL` where no match |  
| `FULL JOIN`                            | all rows of both tables                        |  
| `LEFT JOIN ... WHERE right.id IS NULL` | only left rows **without** a match             |  
| `CROSS JOIN`                           | every combination of rows                      |  
| self join                              | any join of a table with itself, using aliases |  

The circle pictures are only a memory aid. A join does not mix two sets of  
equal things: it combines each row on one side with the *matching rows* on the  
other side. That is why one book with two authors becomes two rows.  

Things to remember:  

- Always write the join condition with `ON` (or `USING`). Avoid `NATURAL JOIN`.  
- Give tables short aliases and use them before every column.  
- Use `LEFT JOIN` when rows without a match must stay in the result.  
- After a `LEFT JOIN`, count a column of the right table: `COUNT(right.id)`.  
- With a `LEFT JOIN`, conditions on the right table go into `ON`.  

## Exercises  

Load a fresh copy of `data/library.sql` and try to solve the tasks yourself.  
Click on a task to see one possible solution.  

<details>
<summary>1. Show every genre with the number of its books, including genres with no books.</summary>

```sql
SELECT g.name AS genre, COUNT(b.id) AS books
FROM genres g
LEFT JOIN books b ON b.genre_id = g.id
GROUP BY g.name
ORDER BY books DESC, genre;
```

```
      genre      | books 
-----------------+-------
 Crime           |     2
 Fantasy         |     2
 Romance         |     2
 Science fiction |     2
 Poetry          |     0
(5 rows)
```

</details>

<details>
<summary>2. How many times was each book borrowed? Include books that were never borrowed.</summary>

```sql
SELECT b.title, COUNT(l.id) AS times_borrowed
FROM books b
LEFT JOIN loans l ON b.id = l.book_id
GROUP BY b.id, b.title
ORDER BY times_borrowed DESC, b.title;
```

```
            title             | times_borrowed 
------------------------------+----------------
 1984                         |              2
 The Hobbit                   |              2
 Dune                         |              1
 Emma                         |              1
 Good Omens                   |              1
 Murder on the Orient Express |              1
 Pride and Prejudice          |              1
 The Murder of Roger Ackroyd  |              1
 Animal Farm                  |              0
(9 rows)
```

</details>

<details>
<summary>3. List all loans of members from Bratislava: member name, book title and loan date.</summary>

```sql
SELECT m.name, b.title, l.loan_date
FROM members m
JOIN loans l ON m.id = l.member_id
JOIN books b ON l.book_id = b.id
WHERE m.city = 'Bratislava'
ORDER BY l.loan_date;
```

```
      name      |            title             | loan_date  
----------------+------------------------------+------------
 Anna Novak     | The Hobbit                   | 2026-09-01
 Anna Novak     | 1984                         | 2026-10-05
 Lucia Kovacova | Murder on the Orient Express | 2026-10-12
 Lucia Kovacova | Good Omens                   | 2026-11-03
 Eva Mala       | Emma                         | 2026-11-20
 Anna Novak     | The Murder of Roger Ackroyd  | 2026-12-01
(6 rows)
```

</details>

<details>
<summary>4. Which genres have no books?</summary>

```sql
SELECT g.name
FROM genres g
LEFT JOIN books b ON b.genre_id = g.id
WHERE b.id IS NULL;
```

```
  name  
--------
 Poetry
(1 row)
```

</details>

<details>
<summary>5. Show all members with their card number. Members without a card must be in the result too.</summary>

```sql
SELECT m.name AS member, c.card_number
FROM members m
LEFT JOIN member_cards c ON m.id = c.member_id
ORDER BY m.id;
```

```
     member     | card_number 
----------------+-------------
 Anna Novak     | LIB-1001
 Peter Horvath  | LIB-1002
 Lucia Kovacova | LIB-1003
 Martin Toth    | LIB-1004
 Eva Mala       | LIB-1005
 Tomas Varga    | 
(6 rows)
```

</details>

<details>
<summary>6. Which members have borrowed a book by Agatha Christie? Show each name only once.</summary>

```sql
SELECT DISTINCT m.name
FROM members m
JOIN loans l ON m.id = l.member_id
JOIN book_authors ba ON l.book_id = ba.book_id
JOIN authors a ON ba.author_id = a.id
WHERE a.name = 'Agatha Christie'
ORDER BY m.name;
```

```
      name      
----------------
 Anna Novak
 Lucia Kovacova
(2 rows)
```

</details>

<details>
<summary>7. Which authors have no books in the library?</summary>

```sql
SELECT a.name
FROM authors a
LEFT JOIN book_authors ba ON a.id = ba.author_id
WHERE ba.book_id IS NULL;
```

```
     name     
--------------
 Isaac Asimov
(1 row)
```

</details>

<details>
<summary>8. Which books have more than one author?</summary>

```sql
SELECT b.title, COUNT(*) AS authors
FROM books b
JOIN book_authors ba ON b.id = ba.book_id
GROUP BY b.id, b.title
HAVING COUNT(*) > 1;
```

```
   title    | authors 
------------+---------
 Good Omens |       2
(1 row)
```

</details>
