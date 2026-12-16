-- Sample data for the SQL guide (sql.md)
-- Population and area values are approximate, rounded figures (around 2024).
-- Run this file again at any time to reset the table to its original state.

DROP TABLE IF EXISTS countries;

CREATE TABLE countries (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(100) NOT NULL UNIQUE,
    continent   VARCHAR(50)  NOT NULL,
    capital     VARCHAR(100),
    population  BIGINT       NOT NULL,
    area_km2    INTEGER      NOT NULL,
    eu_member   BOOLEAN      NOT NULL DEFAULT FALSE
);

INSERT INTO countries (name, continent, capital, population, area_km2, eu_member) VALUES
    ('China',          'Asia',          'Beijing',      1410000000,  9597000, FALSE),
    ('India',          'Asia',          'New Delhi',    1441000000,  3287000, FALSE),
    ('United States',  'North America', 'Washington',    335000000,  9834000, FALSE),
    ('Indonesia',      'Asia',          'Jakarta',       279000000,  1905000, FALSE),
    ('Pakistan',       'Asia',          'Islamabad',     245000000,   882000, FALSE),
    ('Nigeria',        'Africa',        'Abuja',         227000000,   924000, FALSE),
    ('Brazil',         'South America', 'Brasilia',      216000000,  8516000, FALSE),
    ('Bangladesh',     'Asia',          'Dhaka',         173000000,   148000, FALSE),
    ('Russia',         'Europe',        'Moscow',        144000000, 17098000, FALSE),
    ('Mexico',         'North America', 'Mexico City',   129000000,  1964000, FALSE),
    ('Ethiopia',       'Africa',        'Addis Ababa',   127000000,  1104000, FALSE),
    ('Japan',          'Asia',          'Tokyo',         124000000,   378000, FALSE),
    ('Philippines',    'Asia',          'Manila',        114000000,   300000, FALSE),
    ('Egypt',          'Africa',        'Cairo',         113000000,  1002000, FALSE),
    ('Vietnam',        'Asia',          'Hanoi',         100300000,   331000, FALSE),
    ('Turkey',         'Asia',          'Ankara',         85000000,   784000, FALSE),
    ('Germany',        'Europe',        'Berlin',         84000000,   357000, TRUE),
    ('France',         'Europe',        'Paris',          68400000,   552000, TRUE),
    ('United Kingdom', 'Europe',        'London',         68300000,   244000, FALSE),
    ('South Africa',   'Africa',        'Pretoria',       62000000,  1221000, FALSE),
    ('Italy',          'Europe',        'Rome',           58900000,   302000, TRUE),
    ('Kenya',          'Africa',        'Nairobi',        55100000,   580000, FALSE),
    ('South Korea',    'Asia',          'Seoul',          51700000,   100000, FALSE),
    ('Spain',          'Europe',        'Madrid',         48600000,   506000, TRUE),
    ('Argentina',      'South America', 'Buenos Aires',   46000000,  2780000, FALSE),
    ('Canada',         'North America', 'Ottawa',         40100000,  9985000, FALSE),
    ('Poland',         'Europe',        'Warsaw',         36600000,   313000, TRUE),
    ('Australia',      'Oceania',       'Canberra',       26600000,  7692000, FALSE),
    ('Norway',         'Europe',        'Oslo',            5500000,   385000, FALSE),
    ('Slovakia',       'Europe',        'Bratislava',      5400000,    49000, TRUE),
    ('New Zealand',    'Oceania',       'Wellington',      5200000,   268000, FALSE),
    ('Nauru',          'Oceania',       NULL,                12700,       21, FALSE);
