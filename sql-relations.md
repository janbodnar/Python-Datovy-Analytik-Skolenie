# Relations between tables  

In a real database, data is rarely stored in one big table. A library, for  
example, keeps books in one table, authors in another, and members in a third.  
The tables are connected by **relations**: a book belongs to a genre, a member  
borrows books, and so on.  

This guide explains why we split data into several tables, how tables are  
connected with **primary keys** and **foreign keys**, and which kinds of  
relations exist. It is for beginners who know the basics of `SELECT`, `WHERE`  
and `CREATE TABLE` from [sql.md](sql.md). Every query is followed by its  
result, so you can check your own output.  

When you finish, continue with [sql-joins.md](sql-joins.md), which shows how to  
combine related tables in queries.  

## Setup: load the sample data  

All examples use a small library database stored in  
[data/library.sql](data/library.sql). Load it into a database, for example  
`testdb`:  

```bash
psql -d testdb -f data/library.sql
```

The file deletes and recreates all tables every time you run it, so you can  
always go back to the original data.  

This is the whole database. Do not worry about the details yet, we go through  
it piece by piece below.  

```mermaid
erDiagram
    genres ||--o{ books : "has"
    books ||--o{ book_authors : "is written by"
    authors ||--o{ book_authors : "writes"
    members ||--o| member_cards : "has"
    members ||--o{ loans : "borrows"
    books ||--o{ loans : "is borrowed in"
    members |o--o{ members : "recommends"

    genres {
        int id PK
        varchar name
    }
    books {
        int id PK
        varchar title
        int year
        int genre_id FK
    }
    authors {
        int id PK
        varchar name
        varchar country
    }
    book_authors {
        int book_id PK, FK
        int author_id PK, FK
    }
    members {
        int id PK
        varchar name
        varchar city
        int recommended_by FK
    }
    member_cards {
        int id PK
        int member_id FK
        varchar card_number
        date valid_until
    }
    loans {
        int id PK
        int book_id FK
        int member_id FK
        date loan_date
        date return_date
    }
```

Each box is a table. `PK` marks a primary key and `FK` a foreign key. The  
symbols at the ends of the lines say how many rows can be on each side of the  
relation, which we explain in the section [How to read the diagrams](#how-to-read-the-diagrams).  

## Why use more than one table?  

Imagine we store all books in one table, with the genre name written in every  
row:  

| title                        | genre   |  
|------------------------------|---------|  
| Murder on the Orient Express | Crime   |  
| The Murder of Roger Ackroyd  | Crime   |  
| The Hobbit                   | Fantasy |  
| Good Omens                   | Fantasy |  
| Pride and Prejudice          | Romance |  
| Emma                         | Romance |  

It looks simple, but it causes problems as the table grows:  

- **Repeated data.** The text `Romance` is stored again for every romance  
  novel. With thousands of books this wastes space.  
- **Update problems.** If we rename the genre to *Romantic fiction*, we must  
  change every row. If we miss one, the data becomes inconsistent.  
- **Typos.** Nothing stops someone from typing `Romanse` in one row. Then a  
  query for `genre = 'Romance'` silently misses that book.  
- **Missing data.** We cannot store a genre that has no books yet, because a  
  genre exists only as part of a book row.  

The solution is to store each genre **once**, in its own table, and let each  
book point to its genre by a number:  

![One big table split into books and genres](images/sql/normalization.svg)  

This process of splitting data into related tables to avoid repetition is  
called **normalization**. The rule of thumb is simple: *store every fact in  
one place only*.  

## Primary keys and foreign keys  

Two kinds of columns make relations work:  

- A **primary key** (`PRIMARY KEY`) uniquely identifies each row of a table.  
  In our database it is the `id` column in every table. No two rows can have  
  the same `id`, and it can never be `NULL`.  
- A **foreign key** (`REFERENCES`) is a column that stores the primary key of  
  a row in *another* table. It is the "pointer" between the tables.  

This is how the `genres` and `books` tables are created in  
`data/library.sql`:  

```sql
CREATE TABLE genres (
    id    SERIAL PRIMARY KEY,
    name  VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE books (
    id        SERIAL PRIMARY KEY,
    title     VARCHAR(100) NOT NULL,
    year      INTEGER,
    genre_id  INTEGER REFERENCES genres(id)
);
```

`genre_id INTEGER REFERENCES genres(id)` means: *the value in `genre_id` must  
be an `id` that exists in the `genres` table*. By convention, we name a  
foreign key after the table it points to, with `_id` at the end.  

Let us look at the data:  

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

*1984* has `genre_id` 3, so it belongs to *Science fiction*. *Animal Farm* has  
no genre yet: its `genre_id` is `NULL`. A foreign key may be `NULL` unless the  
column is also `NOT NULL`.  

![A foreign key points to a primary key](images/sql/foreign-key.svg)  

### The database protects the relation  

A foreign key is not just a convention. The database checks it on every  
change. We cannot add a book with a genre that does not exist:  

```sql
INSERT INTO books (title, year, genre_id) VALUES ('Unknown Book', 2020, 99);
```

```
ERROR:  insert or update on table "books" violates foreign key constraint "books_genre_id_fkey"
DETAIL:  Key (genre_id)=(99) is not present in table "genres".
```

And we cannot delete a genre while books still point to it, because those  
books would then point to nothing:  

```sql
DELETE FROM genres WHERE id = 1;
```

```
ERROR:  update or delete on table "genres" violates foreign key constraint "books_genre_id_fkey" on table "books"
DETAIL:  Key (id)=(1) is still referenced from table "books".
```

Deleting *Poetry* works, because no book uses it. We do it inside a transaction  
and undo it with `ROLLBACK`, so the data stays unchanged:  

```sql
BEGIN;
DELETE FROM genres WHERE id = 5;
ROLLBACK;
```

```
BEGIN
DELETE 1
ROLLBACK
```

This protection is called **referential integrity**: every reference points to  
a row that really exists.  

### ON DELETE CASCADE  

Sometimes we want the database to delete the dependent rows automatically. The  
table `book_authors` (we meet it below) is defined with `ON DELETE CASCADE`:  

```sql
book_id INTEGER NOT NULL REFERENCES books(id) ON DELETE CASCADE
```

When a book is deleted, its rows in `book_authors` are deleted with it. Again  
we try it inside a transaction:  

```sql
BEGIN;
DELETE FROM books WHERE id = 9;
SELECT * FROM book_authors WHERE book_id = 9;
ROLLBACK;
```

```
BEGIN
DELETE 1
 book_id | author_id 
---------+-----------
(0 rows)

ROLLBACK
```

The link between *Animal Farm* and George Orwell disappeared together with the  
book. Without `ON DELETE CASCADE`, the database refuses the delete instead, as  
we saw with genres. Use `CASCADE` with care: one `DELETE` can then remove rows  
in many tables.  

## How to read the diagrams  

The diagrams in this guide are **entity-relationship (ER) diagrams**. The  
symbol at each end of a line tells how many rows of that table can belong to  
one row on the other side. The notation is called **Crow's Foot**, because the  
three-pronged end looks like a bird's foot. Mermaid, the tool that draws the  
diagrams, writes the symbols slightly differently from the classic notation:  

| Crow's Foot symbol | In Mermaid | meaning |  
|--------------------|------------|---------|  
| `\|\|` | `\|\|` | one and only one (mandatory 1) |  
| `o\|` | `o\|` | zero or one (optional 1) |  
| `\|<` (crow's foot with bar) | `\|{` | one or many (mandatory ≥ 1) |  
| `o<` (circle + crow's foot) | `o{` | zero or many (optional ≥ 0) |  

The circle always means *minimum 0*; the crow's foot means *maximum many*.  
The bar (`|`) means *exactly one*, so together with the crow's foot it means  
*at least one* (mandatory).  

So `genres ||--o{ books` reads: *one genre has zero or more books, and each  
book belongs to exactly one genre*. The `||` end sits at `genres` and the  
`o{` end sits at `books`.  

## One-to-many  

**One-to-many** is the most common relation. One row in the first table is  
related to many rows in the second table, but each row in the second table is  
related to only one row in the first.  

- one genre has many books, each book has one genre  
- one customer has many orders, each order belongs to one customer  
- one department has many employees, each employee works in one department  

```mermaid
erDiagram
    genres ||--o{ books : "has"
    genres {
        int id PK
        varchar name
    }
    books {
        int id PK
        varchar title
        int year
        int genre_id FK
    }
```

**The rule:** the foreign key goes into the table on the *many* side. Each book  
stores one `genre_id`. The genre does not store a list of its books, because  
a column can hold only one value.  

> **Note:** You may also hear the name **many-to-one**. It is the same relation  
> seen from the other side: *many books belong to one genre*.  

To show the books together with their genre names, we connect the tables with  
`JOIN ... ON`. The `ON` part says which columns must match. Joins are  
explained in detail in [sql-joins.md](sql-joins.md).  

```sql
SELECT books.title, genres.name
FROM books
JOIN genres ON books.genre_id = genres.id;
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

*Animal Farm* is missing because it has no genre. Finding the books of one  
genre needs no join at all, just the foreign key:  

```sql
SELECT title FROM books WHERE genre_id = 1;
```

```
            title             
------------------------------
 Murder on the Orient Express
 The Murder of Roger Ackroyd
(2 rows)
```

## One-to-one  

In a **one-to-one** relation, each row in the first table is related to at most  
one row in the second table, and the other way round. In our library, each  
member can have one library card, and each card belongs to one member.  

```mermaid
erDiagram
    members ||--o| member_cards : "has"
    members {
        int id PK
        varchar name
        varchar city
    }
    member_cards {
        int id PK
        int member_id FK "UNIQUE"
        varchar card_number
        date valid_until
    }
```

```sql
CREATE TABLE member_cards (
    id           SERIAL PRIMARY KEY,
    member_id    INTEGER NOT NULL UNIQUE REFERENCES members(id),
    card_number  VARCHAR(20) NOT NULL UNIQUE,
    valid_until  DATE NOT NULL
);
```

The important word is **`UNIQUE`** on the foreign key `member_id`. Without it,  
one member could have many cards, and the relation would be one-to-many. With  
`UNIQUE`, the database allows each `member_id` only once.  

```sql
SELECT * FROM member_cards;
```

```
 id | member_id | card_number | valid_until 
----+-----------+-------------+-------------
  1 |         1 | LIB-1001    | 2027-06-30
  2 |         2 | LIB-1002    | 2027-03-31
  3 |         3 | LIB-1003    | 2027-09-30
  4 |         4 | LIB-1004    | 2026-12-31
  5 |         5 | LIB-1005    | 2027-12-31
(5 rows)
```

Let us try to give Anna (member 1) a second card:  

```sql
INSERT INTO member_cards (member_id, card_number, valid_until)
VALUES (1, 'LIB-2001', '2028-01-31');
```

```
ERROR:  duplicate key value violates unique constraint "member_cards_member_id_key"
DETAIL:  Key (member_id)=(1) already exists.
```

Members with their cards:  

```sql
SELECT members.name, member_cards.card_number, member_cards.valid_until
FROM members
JOIN member_cards ON members.id = member_cards.member_id;
```

```
      name      | card_number | valid_until 
----------------+-------------+-------------
 Anna Novak     | LIB-1001    | 2027-06-30
 Peter Horvath  | LIB-1002    | 2027-03-31
 Lucia Kovacova | LIB-1003    | 2027-09-30
 Martin Toth    | LIB-1004    | 2026-12-31
 Eva Mala       | LIB-1005    | 2027-12-31
(5 rows)
```

The member Tomas Varga has no card yet, so he is not in the result. That is  
why the diagram shows *zero or one* (`o|`) on the card side.  

Why not put the card columns directly into `members`? Often that is the right  
choice. A separate table makes sense when the extra data is optional (not every  
member has a card), is used rarely, or is sensitive and needs different access  
rights.  

## Many-to-many  

In a **many-to-many** relation, a row in the first table can be related to many  
rows in the second table, *and* a row in the second table can be related to  
many rows in the first.  

- a book can have several authors, an author can write several books  
- a student attends many courses, a course has many students  

We cannot store this with a single foreign key: a book would need a list of  
author ids, and an author a list of book ids. The solution is a third table in  
the middle, called a **junction table** (also *link table* or *join table*).  
Each of its rows connects one book with one author.  

```mermaid
erDiagram
    books ||--o{ book_authors : "is written by"
    authors ||--o{ book_authors : "writes"
    books {
        int id PK
        varchar title
    }
    book_authors {
        int book_id PK, FK
        int author_id PK, FK
    }
    authors {
        int id PK
        varchar name
        varchar country
    }
```

A many-to-many relation is really two one-to-many relations: one book has many  
rows in `book_authors`, and one author has many rows in `book_authors`.  

```sql
CREATE TABLE book_authors (
    book_id    INTEGER NOT NULL REFERENCES books(id) ON DELETE CASCADE,
    author_id  INTEGER NOT NULL REFERENCES authors(id) ON DELETE CASCADE,
    PRIMARY KEY (book_id, author_id)
);
```

The primary key consists of **two columns**. It means that the *combination*  
of `book_id` and `author_id` must be unique, so the same author cannot be added  
to the same book twice.  

```sql
SELECT * FROM book_authors;
```

```
 book_id | author_id 
---------+-----------
       1 |         1
       2 |         2
       3 |         3
       4 |         4
       5 |         5
       5 |         6
       6 |         2
       7 |         3
       8 |         7
       9 |         1
(10 rows)
```

Book 5 (*Good Omens*) appears twice, because it has two authors. Author 1  
(George Orwell) also appears twice, because he wrote two of our books:  

![Many-to-many relation through a junction table](images/sql/many-to-many.svg)  

Adding an existing pair again fails:  

```sql
INSERT INTO book_authors (book_id, author_id) VALUES (1, 1);
```

```
ERROR:  duplicate key value violates unique constraint "book_authors_pkey"
DETAIL:  Key (book_id, author_id)=(1, 1) already exists.
```

To show titles with author names, we join all three tables:  

```sql
SELECT books.title, authors.name
FROM books
JOIN book_authors ON books.id = book_authors.book_id
JOIN authors ON book_authors.author_id = authors.id
ORDER BY books.title;
```

```
            title             |       name       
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

### A junction table with its own data  

A junction table can store more than the two foreign keys. The table `loans`  
connects members and books, which is also a many-to-many relation: a member  
borrows many books, and a book is borrowed by many members over time. Each loan  
also has its own data: when the book was borrowed and when it was returned.  

```mermaid
erDiagram
    members ||--o{ loans : "borrows"
    books ||--o{ loans : "is borrowed in"
    members {
        int id PK
        varchar name
    }
    loans {
        int id PK
        int book_id FK
        int member_id FK
        date loan_date
        date return_date
    }
    books {
        int id PK
        varchar title
    }
```

Here we use a separate `id` column as the primary key instead of the pair  
`(book_id, member_id)`, because the same member can borrow the same book more  
than once.  

```sql
SELECT * FROM loans;
```

```
 id | book_id | member_id | loan_date  | return_date 
----+---------+-----------+------------+-------------
  1 |       4 |         1 | 2026-09-01 | 2026-09-20
  2 |       1 |         1 | 2026-10-05 | 2026-10-25
  3 |       2 |         2 | 2026-10-10 | 2026-11-02
  4 |       3 |         3 | 2026-10-12 | 2026-10-30
  5 |       5 |         3 | 2026-11-03 | 
  6 |       4 |         4 | 2026-11-05 | 2026-11-28
  7 |       8 |         2 | 2026-11-15 | 
  8 |       6 |         5 | 2026-11-20 | 2026-12-10
  9 |       7 |         1 | 2026-12-01 | 
 10 |       1 |         4 | 2026-12-03 | 
(10 rows)
```

A loan without a `return_date` means the book has not been returned yet. Who  
has a book at home right now?  

```sql
SELECT members.name, books.title, loans.loan_date
FROM loans
JOIN members ON loans.member_id = members.id
JOIN books ON loans.book_id = books.id
WHERE loans.return_date IS NULL
ORDER BY loans.loan_date;
```

```
      name      |            title            | loan_date  
----------------+-----------------------------+------------
 Lucia Kovacova | Good Omens                  | 2026-11-03
 Peter Horvath  | Dune                        | 2026-11-15
 Anna Novak     | The Murder of Roger Ackroyd | 2026-12-01
 Martin Toth    | 1984                        | 2026-12-03
(4 rows)
```

Because `loans` points to `books`, a book with loans cannot be deleted. There  
is no `ON DELETE CASCADE` here on purpose: we do not want to lose the loan  
history by accident.  

```sql
DELETE FROM books WHERE id = 1;
```

```
ERROR:  update or delete on table "books" violates foreign key constraint "loans_book_id_fkey" on table "loans"
DETAIL:  Key (id)=(1) is still referenced from table "loans".
```

## Self-referencing relation  

A foreign key can also point to the **same table**. In our library, a new  
member may have been recommended by an existing member. The column  
`recommended_by` stores the `id` of another member:  

```sql
CREATE TABLE members (
    id              SERIAL PRIMARY KEY,
    name            VARCHAR(100) NOT NULL,
    city            VARCHAR(50),
    recommended_by  INTEGER REFERENCES members(id)
);
```

```sql
SELECT * FROM members;
```

```
 id |      name      |    city    | recommended_by 
----+----------------+------------+----------------
  1 | Anna Novak     | Bratislava |               
  2 | Peter Horvath  | Kosice     |              1
  3 | Lucia Kovacova | Bratislava |              1
  4 | Martin Toth    | Zilina     |              2
  5 | Eva Mala       | Bratislava |               
  6 | Tomas Varga    | Nitra      |              3
(6 rows)
```

The data forms a tree: Anna recommended Peter and Lucia, Peter recommended  
Martin, and Lucia recommended Tomas. Eva joined on her own.  

```mermaid
flowchart TD
    Anna["Anna Novak (1)"] --> Peter["Peter Horvath (2)"]
    Anna --> Lucia["Lucia Kovacova (3)"]
    Peter --> Martin["Martin Toth (4)"]
    Lucia --> Tomas["Tomas Varga (6)"]
    Eva["Eva Mala (5)"]
```

Other typical examples are employees and their managers (a manager is also an  
employee), or categories and subcategories.  

To show each member with the name of the person who recommended them, we join  
the table with itself. Each copy needs its own short name (an *alias*), here  
`m` for the member and `r` for the recommender:  

```sql
SELECT m.name, r.name AS recommended_by
FROM members m
JOIN members r ON m.recommended_by = r.id;
```

```
      name      | recommended_by 
----------------+----------------
 Peter Horvath  | Anna Novak
 Lucia Kovacova | Anna Novak
 Martin Toth    | Peter Horvath
 Tomas Varga    | Lucia Kovacova
(4 rows)
```

This is called a *self join*, see [sql-joins.md](sql-joins.md#self-join).  

## Summary  

| relation         | example in our library          | how it is built                                  |  
|------------------|---------------------------------|--------------------------------------------------|  
| one-to-many      | genre → books                   | foreign key in the "many" table (`books.genre_id`) |  
| one-to-one       | member → library card           | foreign key with `UNIQUE` (`member_cards.member_id`) |  
| many-to-many     | books ↔ authors                 | junction table with two foreign keys (`book_authors`) |  
| many-to-many with data | members ↔ books (loans)   | junction table with extra columns (`loans`)      |  
| self-referencing | member → recommending member    | foreign key to the same table (`members.recommended_by`) |  

Rules to remember:  

- Every table gets a primary key, usually a column `id`.  
- A foreign key always goes on the *many* side of a relation.  
- `UNIQUE` on a foreign key turns one-to-many into one-to-one.  
- Many-to-many always needs a junction table.  
- Foreign keys protect your data: the database rejects references to rows that  
  do not exist.  

## Exercises  

Load a fresh copy of `data/library.sql` and try to solve the tasks yourself.  
Click on a task to see one possible solution.  

<details>
<summary>1. Which genre does the book <i>Dune</i> belong to?</summary>

```sql
SELECT b.title, g.name AS genre
FROM books b
JOIN genres g ON b.genre_id = g.id
WHERE b.title = 'Dune';
```

```
 title |      genre      
-------+-----------------
 Dune  | Science fiction
(1 row)
```

</details>

<details>
<summary>2. Try to give Eva Mala (member 5) a second library card. What happens and why?</summary>

```sql
INSERT INTO member_cards (member_id, card_number, valid_until)
VALUES (5, 'LIB-2005', '2028-12-31');
```

```
ERROR:  duplicate key value violates unique constraint "member_cards_member_id_key"
DETAIL:  Key (member_id)=(5) already exists.
```

The `UNIQUE` constraint on `member_cards.member_id` keeps the relation  
one-to-one: each member can have only one card.  

</details>

<details>
<summary>3. List all books written by Jane Austen, oldest first.</summary>

```sql
SELECT b.title, b.year
FROM authors a
JOIN book_authors ba ON a.id = ba.author_id
JOIN books b ON ba.book_id = b.id
WHERE a.name = 'Jane Austen'
ORDER BY b.year;
```

```
        title        | year 
---------------------+------
 Pride and Prejudice | 1813
 Emma                | 1815
(2 rows)
```

</details>

<details>
<summary>4. Who recommended Tomas Varga?</summary>

```sql
SELECT r.name AS recommended_by
FROM members m
JOIN members r ON m.recommended_by = r.id
WHERE m.name = 'Tomas Varga';
```

```
 recommended_by 
----------------
 Lucia Kovacova
(1 row)
```

</details>

<details>
<summary>5. Which library cards expire before 1 June 2027? Show the member's name too.</summary>

```sql
SELECT m.name, c.card_number, c.valid_until
FROM members m
JOIN member_cards c ON m.id = c.member_id
WHERE c.valid_until < '2027-06-01'
ORDER BY c.valid_until;
```

```
     name      | card_number | valid_until 
---------------+-------------+-------------
 Martin Toth   | LIB-1004    | 2026-12-31
 Peter Horvath | LIB-1002    | 2027-03-31
(2 rows)
```

</details>

<details>
<summary>6. Design a table <code>reviews</code>: a member can rate a book from 1 to 5 and write a comment, but can review each book only once. Which relation is it?</summary>

It is a many-to-many relation between members and books with its own data,  
just like `loans`. The `UNIQUE (book_id, member_id)` constraint allows only  
one review per member and book.  

```sql
CREATE TABLE reviews (
    id         SERIAL PRIMARY KEY,
    book_id    INTEGER NOT NULL REFERENCES books(id),
    member_id  INTEGER NOT NULL REFERENCES members(id),
    rating     INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment    TEXT,
    UNIQUE (book_id, member_id)
);

INSERT INTO reviews (book_id, member_id, rating, comment)
VALUES (4, 1, 5, 'A wonderful adventure');

INSERT INTO reviews (book_id, member_id, rating) VALUES (4, 1, 3);
```

```
CREATE TABLE
INSERT 0 1
ERROR:  duplicate key value violates unique constraint "reviews_book_id_member_id_key"
DETAIL:  Key (book_id, member_id)=(4, 1) already exists.
```

Remove the table again with `DROP TABLE reviews;`.  

</details>
