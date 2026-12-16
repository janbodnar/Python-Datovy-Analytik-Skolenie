-- Sample library database for the guides sql-relations.md and sql-joins.md
-- Run this file again at any time to reset all tables to their original state.

DROP TABLE IF EXISTS loans, member_cards, members, book_authors, authors, books, genres CASCADE;

-- One genre has many books (one-to-many)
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

-- A book can have many authors and an author can write many books (many-to-many)
CREATE TABLE authors (
    id       SERIAL PRIMARY KEY,
    name     VARCHAR(100) NOT NULL,
    country  VARCHAR(50)
);

CREATE TABLE book_authors (
    book_id    INTEGER NOT NULL REFERENCES books(id) ON DELETE CASCADE,
    author_id  INTEGER NOT NULL REFERENCES authors(id) ON DELETE CASCADE,
    PRIMARY KEY (book_id, author_id)
);

-- A member may have been recommended by another member (self-referencing)
CREATE TABLE members (
    id              SERIAL PRIMARY KEY,
    name            VARCHAR(100) NOT NULL,
    city            VARCHAR(50),
    recommended_by  INTEGER REFERENCES members(id)
);

-- Each member has at most one library card (one-to-one)
CREATE TABLE member_cards (
    id           SERIAL PRIMARY KEY,
    member_id    INTEGER NOT NULL UNIQUE REFERENCES members(id),
    card_number  VARCHAR(20) NOT NULL UNIQUE,
    valid_until  DATE NOT NULL
);

-- Members borrow books (many-to-many with extra data)
CREATE TABLE loans (
    id           SERIAL PRIMARY KEY,
    book_id      INTEGER NOT NULL REFERENCES books(id),
    member_id    INTEGER NOT NULL REFERENCES members(id),
    loan_date    DATE NOT NULL,
    return_date  DATE
);

INSERT INTO genres (name) VALUES
    ('Crime'),
    ('Fantasy'),
    ('Science fiction'),
    ('Romance'),
    ('Poetry');

INSERT INTO books (title, year, genre_id) VALUES
    ('1984',                         1949, 3),
    ('Pride and Prejudice',          1813, 4),
    ('Murder on the Orient Express', 1934, 1),
    ('The Hobbit',                   1937, 2),
    ('Good Omens',                   1990, 2),
    ('Emma',                         1815, 4),
    ('The Murder of Roger Ackroyd',  1926, 1),
    ('Dune',                         1965, 3),
    ('Animal Farm',                  1945, NULL);

INSERT INTO authors (name, country) VALUES
    ('George Orwell',    'United Kingdom'),
    ('Jane Austen',      'United Kingdom'),
    ('Agatha Christie',  'United Kingdom'),
    ('J. R. R. Tolkien', 'United Kingdom'),
    ('Terry Pratchett',  'United Kingdom'),
    ('Neil Gaiman',      'United Kingdom'),
    ('Frank Herbert',    'United States'),
    ('Isaac Asimov',     'United States');

INSERT INTO book_authors (book_id, author_id) VALUES
    (1, 1), (2, 2), (3, 3), (4, 4), (5, 5),
    (5, 6), (6, 2), (7, 3), (8, 7), (9, 1);

INSERT INTO members (name, city, recommended_by) VALUES
    ('Anna Novak',     'Bratislava', NULL),
    ('Peter Horvath',  'Kosice',     1),
    ('Lucia Kovacova', 'Bratislava', 1),
    ('Martin Toth',    'Zilina',     2),
    ('Eva Mala',       'Bratislava', NULL),
    ('Tomas Varga',    'Nitra',      3);

INSERT INTO member_cards (member_id, card_number, valid_until) VALUES
    (1, 'LIB-1001', '2027-06-30'),
    (2, 'LIB-1002', '2027-03-31'),
    (3, 'LIB-1003', '2027-09-30'),
    (4, 'LIB-1004', '2026-12-31'),
    (5, 'LIB-1005', '2027-12-31');

INSERT INTO loans (book_id, member_id, loan_date, return_date) VALUES
    (4, 1, '2026-09-01', '2026-09-20'),
    (1, 1, '2026-10-05', '2026-10-25'),
    (2, 2, '2026-10-10', '2026-11-02'),
    (3, 3, '2026-10-12', '2026-10-30'),
    (5, 3, '2026-11-03', NULL),
    (4, 4, '2026-11-05', '2026-11-28'),
    (8, 2, '2026-11-15', NULL),
    (6, 5, '2026-11-20', '2026-12-10'),
    (7, 1, '2026-12-01', NULL),
    (1, 4, '2026-12-03', NULL);
