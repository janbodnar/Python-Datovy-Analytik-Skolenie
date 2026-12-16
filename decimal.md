# Decimal: exact calculations with decimal numbers

When you work with money, small calculation errors are not acceptable. An
invoice must add up to the last cent. Normal Python numbers with a decimal
point (`float`) cannot always guarantee that. The `Decimal` type from the
`decimal` module can.

In this tutorial we learn:

1. Why floats are sometimes imprecise
2. How to create `Decimal` numbers correctly
3. Calculating and comparing with `Decimal`
4. Rounding money to cents
5. Rounding modes
6. Precision
7. Fractions
8. A practical example: an invoice
9. `Decimal` in Pandas

## Step 1: Floats are not always exact

Try this in Python:

```python
print(0.1 + 0.2)
print(0.6 + 0.7)
```

```
0.30000000000000004
1.2999999999999998
```

Why? A computer stores a `float` in **binary** (base 2). Some numbers that are
simple in our decimal system, such as `0.1`, cannot be written exactly in
binary. It is like trying to write 1/3 in decimal: `0.3333...` never ends, so
it has to stop somewhere. Python stores the closest possible binary number,
and the small difference shows up in results.

The errors can add up:

```python
total = 0.0
for _ in range(10):
    total += 0.1

print(total)
```

```
0.9999999999999999
```

Ten times 10 cents should be exactly 1. For science and statistics this tiny
error does not matter. For money, it does.

## Step 2: Create Decimal numbers

`Decimal` stores numbers in **decimal** (base 10), the same way people write
them. First, import it:

```python
from decimal import Decimal
```

### Always create Decimals from strings

This is the most important rule in this tutorial. Compare:

```python
print(Decimal('0.1'))
print(Decimal(0.1))
```

```
0.1
0.1000000000000000055511151231257827021181583404541015625
```

`Decimal(0.1)` receives a float. The float `0.1` is already imprecise, and
`Decimal` copies that imprecise value exactly. `Decimal('0.1')` receives text,
so it gets exactly 0.1.

> **Rule:** write `Decimal('0.1')` with quotes, not `Decimal(0.1)`.
> Whole numbers are safe either way: `Decimal(5)` is exactly 5.

## Step 3: Calculate and compare

`Decimal` numbers work with the normal operators `+`, `-`, `*`, and `/`:

```python
from decimal import Decimal

price = Decimal('19.99')

print(price * 3)
print(Decimal('10') / Decimal('4'))
print(Decimal('2.50') + Decimal('1.5'))
```

```
59.97
2.5
4.00
```

Notice `4.00`: `Decimal` keeps the number of decimal places. `2.50` has two
places, so the result has two places as well. This is handy for money.

### Comparing

Because of the binary error, comparing floats can give surprising results:

```python
from decimal import Decimal

x = 0.1 + 0.1 + 0.1
print(x == 0.3)

y = Decimal('0.1') + Decimal('0.1') + Decimal('0.1')
print(y == Decimal('0.3'))
```

```
False
True
```

> **Tip:** if you must compare floats, use `math.isclose(x, 0.3)`. It checks
> whether two numbers are *almost* equal.

### Do not mix Decimal and float

`Decimal` works together with whole numbers, but not with floats:

```python
from decimal import Decimal

print(Decimal('5') + 2)
print(Decimal('1.5') + 1.5)
```

```
7
TypeError: unsupported operand type(s) for +: 'decimal.Decimal' and 'float'
```

Python stops you on purpose. Mixing the two would bring the float error back.
Write `Decimal('1.5')` instead of `1.5`.

## Step 4: Round money to cents

Calculations often produce more decimal places than we want. For example,
a discount or a tax can give a price such as `7.325`, but we pay in whole
cents.

To round to cents, use the `quantize` method. Its argument is an example of
the result format: `Decimal('0.01')` means "two decimal places". In the same
way, `Decimal('1')` means whole units and `Decimal('0.1')` means one decimal
place.

```python
from decimal import Decimal, ROUND_HALF_UP

price = Decimal('7.325')
cent = Decimal('0.01')

print(price.quantize(cent))
print(price.quantize(cent, rounding=ROUND_HALF_UP))
```

```
7.32
7.33
```

Why are the results different? A `5` at the end is exactly in the middle, so
there are two reasonable ways to round it:

- `ROUND_HALF_UP` rounds the 5 away from zero: `7.325` → `7.33`. This is how
  most people learned to round at school.
- `ROUND_HALF_EVEN` is the **default**. It rounds to the even neighbour:
  `7.325` → `7.32` (2 is even). This is also called **banker's rounding**.
  Exact ties are split between rounding up and down, so they do not
  systematically push a large total upward.

> **Which one should I use?** Follow the rules of your country, company, or
> tax office. Invoices often use `ROUND_HALF_UP`. Step 5 shows all modes and
> explains when to use them.

### Python's `round` and floats

Python's built-in `round` uses banker's rounding for floats. For `Decimal`
values it uses the current context's rounding mode (which defaults to
`ROUND_HALF_EVEN`).

```python
print(round(0.5), round(1.5), round(2.5))
```

```
0 2 2
```

With floats there is another surprise:

```python
from decimal import Decimal

print(round(2.675, 2))
print(round(Decimal('2.675'), 2))
```

```
2.67
2.68
```

The float `2.675` is really stored as `2.67499999...`, so it is rounded down.
The `Decimal` is exactly `2.675`, so banker's rounding gives `2.68`
(8 is even).

## Step 5: Rounding modes

The `decimal` module has several rounding modes. You choose one with the
`rounding=` argument of `quantize`. The default is `ROUND_HALF_EVEN`. This
example rounds five carefully chosen numbers to two decimal places with the
seven common modes:

```python
from decimal import (Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN,
                     ROUND_HALF_DOWN, ROUND_DOWN, ROUND_UP,
                     ROUND_CEILING, ROUND_FLOOR)

modes = [
    ('ROUND_HALF_UP', ROUND_HALF_UP),
    ('ROUND_HALF_EVEN', ROUND_HALF_EVEN),
    ('ROUND_HALF_DOWN', ROUND_HALF_DOWN),
    ('ROUND_DOWN', ROUND_DOWN),
    ('ROUND_UP', ROUND_UP),
    ('ROUND_CEILING', ROUND_CEILING),
    ('ROUND_FLOOR', ROUND_FLOOR),
]

numbers = ['2.341', '2.345', '2.349', '2.355', '-2.345']
cent = Decimal('0.01')

print(f"{'':18}", *(f'{n:>8}' for n in numbers))

for name, mode in modes:
    rounded = [Decimal(n).quantize(cent, rounding=mode) for n in numbers]
    print(f'{name:18}', *(f'{r:>8}' for r in rounded))
```

```
                      2.341    2.345    2.349    2.355   -2.345
ROUND_HALF_UP          2.34     2.35     2.35     2.36    -2.35
ROUND_HALF_EVEN        2.34     2.34     2.35     2.36    -2.34
ROUND_HALF_DOWN        2.34     2.34     2.35     2.35    -2.34
ROUND_DOWN             2.34     2.34     2.34     2.35    -2.34
ROUND_UP               2.35     2.35     2.35     2.36    -2.35
ROUND_CEILING          2.35     2.35     2.35     2.36    -2.34
ROUND_FLOOR            2.34     2.34     2.34     2.35    -2.35
```

The numbers were chosen to show the differences:

- `2.345` and `2.355` are exact ties: the digit we drop is a `5` with nothing
  after it. `2.345` is between `2.34` and `2.35`; `2.355` is between `2.35`
  and `2.36`.
- `2.341` is below the midpoint and `2.349` is above it, so modes that always
  round in one direction differ there.
- `-2.345` shows the difference between modes that work *away from zero* and
  modes that work toward positive or negative infinity.

| Mode | Rule | Example (to cents) | When to use |
|---|---|---|---|
| `ROUND_HALF_UP` | Nearest value; ties away from zero | `2.345 → 2.35`, `-2.345 → -2.35` | Invoices, prices, and taxes when the rule says to round halves up; usual school rounding |
| `ROUND_HALF_EVEN` | Nearest value; ties to the even digit (default) | `2.345 → 2.34`, `2.355 → 2.36` | Default; statistics, science, and long runs of financial calculations where ties should not always round up |
| `ROUND_HALF_DOWN` | Nearest value; ties toward zero | `2.355 → 2.35`, `-2.345 → -2.34` | Rare: only when a contract or specification requires ties toward zero |
| `ROUND_DOWN` | Toward zero (cuts off extra digits) | `2.349 → 2.34`, `-2.349 → -2.34` | Truncating digits, or limits for positive amounts where you must not round up |
| `ROUND_UP` | Away from zero | `2.341 → 2.35`, `-2.341 → -2.35` | Conservative upper estimates; billing or ordering whole units when any fraction must be covered |
| `ROUND_CEILING` | Toward positive infinity | `2.341 → 2.35`, `-2.341 → -2.34` | Matches `math.ceil`: minimum whole units needed (pages, boxes, seats, time slots) |
| `ROUND_FLOOR` | Toward negative infinity | `2.349 → 2.34`, `-2.349 → -2.35` | Matches `math.floor`: maximum whole units that fit; conservative lower bound |

Look at the `-2.345` column. `ROUND_UP` gives `-2.35`, but `ROUND_CEILING`
gives `-2.34`. `ROUND_UP`, `ROUND_DOWN`, `ROUND_HALF_UP`, and
`ROUND_HALF_DOWN` are relative to zero, so negative numbers mirror positive
ones. `ROUND_CEILING` and `ROUND_FLOOR` are relative to the number line:
ceiling goes toward the larger number (positive infinity), floor toward the
smaller one (negative infinity). For negative numbers, that is a difference.

### Which mode should I use?

- **No special rule:** keep the default `ROUND_HALF_EVEN`.
- **Invoices and tax:** use `ROUND_HALF_UP` when your country, company, or tax
  rules require it. Also check *where* to round: on each line item, on each
  tax rate, or once on the invoice total.
- **"At least" / round up:** use `ROUND_CEILING` for a mathematical ceiling,
  or `ROUND_UP` for "away from zero". For positive amounts they give the same
  result.
- **"At most" / round down:** use `ROUND_FLOOR` for a mathematical floor, or
  `ROUND_DOWN` for truncation toward zero. For positive amounts they give the
  same result.
- **Special rules:** use `ROUND_HALF_DOWN` only when a contract or
  specification explicitly asks for ties toward zero.

> **One more mode:** Python also defines `ROUND_05UP`. It is part of the
> decimal specification and is rarely needed in application code; the seven
> modes above cover almost all practical cases.

## Step 6: Precision

A float keeps about 15–17 significant digits. A `Decimal` keeps **28** by
default:

```python
from decimal import Decimal

print(1 / 3)
print(Decimal(1) / Decimal(3))
```

```
0.3333333333333333
0.3333333333333333333333333333
```

You can change the precision with `getcontext().prec`. Here we use 50 digits:

```python
import math
from decimal import Decimal, getcontext

getcontext().prec = 50

print(Decimal(2).sqrt())
print(Decimal(math.sqrt(2)))
```

```
1.4142135623730950488016887242096980785696718753769
1.4142135623730951454746218587388284504413604736328125
```

The first line is the square root of 2 correct to 50 digits. The second line
is the float result of `math.sqrt`, copied into a `Decimal`. It is correct
only up to `1.414213562373095`. After that, the digits are the binary error.

### Change precision only for a moment

`getcontext().prec` changes the precision for the whole program. To change it
only for a few lines, use `localcontext`:

```python
from decimal import Decimal, localcontext

with localcontext() as ctx:
    ctx.prec = 5
    print(Decimal(1) / Decimal(7))

print(Decimal(1) / Decimal(7))
```

```
0.14286
0.1428571428571428571428571429
```

Inside the `with` block, the precision is 5 digits. After the block, it is
back to the default 28.

> **Note:** precision counts **all significant digits**, not decimal places.
> To get a fixed number of decimal places (for example cents), use `quantize`
> from Step 4.

## Step 7: Fractions

`Decimal` solves the problem with 0.1, but it still cannot store 1/3 exactly:

```python
from decimal import Decimal

third = Decimal(1) / Decimal(3)

print(third * 3)
print(third * 3 == 1)
```

```
0.9999999999999999999999999999
False
```

For exact fractions, Python has the `fractions` module. A `Fraction` stores a
ratio of two whole numbers: a numerator and a denominator. It keeps the ratio
reduced to the smallest whole numbers, and arithmetic stays exact:

```python
from fractions import Fraction

third = Fraction(1, 3)

print(third)
print(third * 3)
print(third * 3 == 1)
print(Fraction(1, 3) + Fraction(1, 6))
print(Fraction(2, 4))
print(third.numerator, third.denominator)
```

```
1/3
1
True
1/2
1/2
1 3
```

`Fraction(2, 4)` is automatically reduced to `1/2`. You can read the two parts
directly with `.numerator` and `.denominator`.

### Create Fractions from whole numbers or strings

Just like with `Decimal`, do not create a `Fraction` from a float if you want
an exact value:

```python
from decimal import Decimal
from fractions import Fraction

print(Fraction(Decimal('0.1')))
print(Fraction('0.1'))
print(Fraction(0.1))
```

```
1/10
1/10
3602879701896397/36028797018963968
```

`Fraction(Decimal('0.1'))` and `Fraction('0.1')` get exactly one tenth.
`Fraction(0.1)` starts from the imprecise binary float from Step 1, so it
copies that huge fraction instead.

> **Rule:** build a `Fraction` from whole numbers (`Fraction(1, 3)`), a decimal
> string (`Fraction('0.1')`), or a `Decimal`, not from a float.

### Where are Fractions used?

Use `Fraction` when you need an **exact ratio** and the result can stay as a
ratio:

- **Sharing and scaling:** dividing 5 pizzas among 3 people gives `5/3` of a
  pizza each. Scaling a recipe by `3/2` multiplies the amounts exactly.
- **Ratios and proportions:** `Fraction(1, 3) == Fraction(2, 6)` is `True`.
  Comparing ratios does not involve any rounding.
- **Probability and maths:** with a fair die, the chance of rolling a 1 or a 2
  is `Fraction(1, 6) + Fraction(1, 6)`, which is `1/3` exactly.
- **Geometry and measurement:** a slope of `1/3` stays exact when you combine
  or compare it with other slopes.

`Fraction` is **not** a good fit for money: money needs a fixed number of
decimal places and a defined rounding rule, so use `Decimal` there. Fractions
are also slower than floats, and denominators can grow very large in long
calculations. When you finally need an approximate number (for a chart or a
report), convert at the end: `float(Fraction(1, 3))` gives
`0.3333333333333333`.

> **Mixing types:** do not mix `Fraction` with `Decimal` in one calculation;
> Python raises `TypeError`. `Fraction + float` silently returns a float, so
> the result is no longer exact. Convert explicitly if you need to combine
> them.

| Type | Best for | Example |
|---|---|---|
| `float` | Science, statistics, fast approximate numbers | `0.1 + 0.2` (the tiny binary error is acceptable) |
| `Decimal` | Money, invoices, fixed decimal places and rounding | `Decimal('19.99') * 3` |
| `Fraction` | Exact ratios, proportions, probability, maths | `Fraction(1, 3) * 3 == 1` |

## Step 8: Example – an invoice

Let's put it all together. We calculate an invoice with 20 % VAT and round the
amounts to cents.

```python
from decimal import Decimal, ROUND_HALF_UP

cent = Decimal('0.01')
vat_rate = Decimal('0.20')

items = [
    ('Coffee', Decimal('4.35'), 3),
    ('Croissant', Decimal('2.15'), 2),
    ('Orange juice', Decimal('3.49'), 1),
]

subtotal = Decimal('0')

for name, price, quantity in items:
    line_total = price * quantity
    subtotal += line_total
    print(f'{name:15} {quantity} x {price:>5} = {line_total:>6}')

vat = (subtotal * vat_rate).quantize(cent, rounding=ROUND_HALF_UP)
total = subtotal + vat

print('-' * 34)
print(f'{"Subtotal":26} {subtotal:>7}')
print(f'{"VAT 20 %":26} {vat:>7}')
print(f'{"Total":26} {total:>7}')
```

```
Coffee          3 x  4.35 =  13.05
Croissant       2 x  2.15 =   4.30
Orange juice    1 x  3.49 =   3.49
----------------------------------
Subtotal                     20.84
VAT 20 %                      4.17
Total                        25.01
```

- Prices are created from strings.
- `price * quantity` multiplies a `Decimal` by a whole number, which is safe.
- The VAT is `4.168`, rounded to `4.17` with `ROUND_HALF_UP`.

## Step 9: Decimal in Pandas

Pandas has no built-in decimal column type. Number columns are `int64` or
`float64`. But a column can hold Python `Decimal` objects. We use the file
`data/products.csv`:

```
id,product_name,category,unit_price,units_in_stock
1,Chai,Beverages,18.0,39
2,Chang,Beverages,19.0,17
3,Aniseed Syrup,Condiments,10.0,13
...
```

### The float problem in Pandas

First, we load the file in the usual way. We raise the prices of all
beverages by 13 % and calculate the value of the stock:

```python
import pandas as pd

df = pd.read_csv('data/products.csv')

print(df['unit_price'].dtype)

beverages = df[df['category'] == 'Beverages']
value = (beverages['unit_price'] * 1.13 * beverages['units_in_stock']).sum()

print(value)
```

```
float64
14102.682499999999
```

The correct result is `14102.6825`. The float error is back.

### Load a column as Decimal

The `converters` parameter of `read_csv` runs a function on each value of a
column while the file is being read. `Decimal` itself works as that function:
`Decimal('18.0')` turns the text into a decimal number.

```python
import pandas as pd
from decimal import Decimal

df = pd.read_csv('data/products.csv', converters={'unit_price': Decimal})

print(df.dtypes)
print(df['unit_price'].head(3).tolist())
```

```
id                 int64
product_name         str
category             str
unit_price        object
units_in_stock     int64
dtype: object
[Decimal('18.0'), Decimal('19.0'), Decimal('10.0')]
```

The column type is `object`. That means "general Python objects". Each value
is a real `Decimal`.

> **Why does this work?** The converter gets the *text* from the file, such as
> `'18.0'`. So the values never go through a float. This follows the rule from
> Step 2.

Now the same calculation is exact. Remember that `1.13` must also be a
`Decimal`:

```python
beverages = df[df['category'] == 'Beverages']
value = (beverages['unit_price'] * Decimal('1.13') * beverages['units_in_stock']).sum()

print(value)
```

```
14102.6825
```

If you forget and write `* 1.13`, you get the `TypeError` from Step 3.

### Round a column to cents

In Step 4 we used `quantize` on a single `Decimal`. A Pandas `Series` does
not have a `quantize` method, and because the column has dtype `object`,
Pandas cannot run the operation as a fast numeric vector operation either.
Instead, `map` walks through the column, calls a function once for each
`Decimal` value, and returns a new Series with the rounded values.

A named function is easier to reuse and test than a lambda:

```python
from decimal import ROUND_HALF_UP

cent = Decimal('0.01')

def to_cents(value):
    return value.quantize(cent, rounding=ROUND_HALF_UP)

df['unit_price'] = df['unit_price'].map(to_cents)

print(df['unit_price'].head(3).tolist())
print(df['unit_price'].dtype)
```

```
[Decimal('18.00'), Decimal('19.00'), Decimal('10.00')]
object
```

`map` applies `to_cents` to every value in the column. The result is still
an `object` column (Pandas has no built-in `Decimal` dtype), but every value
is now a `Decimal` with exactly two decimal places: `18.0` becomes `18.00`,
and a value such as `21.345` would become `21.35` with `ROUND_HALF_UP`.

The shorter version with an anonymous function does the same thing:
`df['unit_price'].map(lambda x: x.quantize(cent))`. Without the `rounding=`
argument, `quantize` uses the default `ROUND_HALF_EVEN` from Step 4. In real
code, pass the mode your invoice or accounting rule requires explicitly, as
`to_cents` does above. `apply(to_cents)` also works, but `map` is the usual
choice for changing every value of a Series one by one.

> **Missing values:** if a column can contain `None` or `NaN`, handle it in
> the function before calling `quantize`, for example by returning the
> missing value unchanged when `pd.isna(value)` is true.

### A new column with a new price

We add a column with the price increased by 13 % and rounded to cents:

```python
df['new_price'] = (df['unit_price'] * Decimal('1.13')).map(
    lambda x: x.quantize(cent, rounding=ROUND_HALF_UP)
)

print(df[['product_name', 'unit_price', 'new_price']].head())
```

```
                   product_name unit_price new_price
0                          Chai      18.00     20.34
1                         Chang      19.00     21.47
2                 Aniseed Syrup      10.00     11.30
3  Chef Anton's Cajun Seasoning      22.00     24.86
4        Chef Anton's Gumbo Mix      21.35     24.13
```

### Group and sum

Multiplication, `sum`, and `groupby` work as usual:

```python
df['stock_value'] = df['unit_price'] * df['units_in_stock']

print(df.groupby('category')['stock_value'].sum())
print('Total:', df['stock_value'].sum())
```

```
category
Beverages         12480.25
Condiments        12023.55
Confections       10392.20
Dairy Products    11271.20
Grains/Cereals     5594.50
Meat/Poultry       5729.45
Produce            3549.35
Seafood           13010.35
Name: stock_value, dtype: object
Total: 74050.85
```

### Filter and sort

Comparisons work too. Compare with a `Decimal` (or a whole number):

```python
expensive = df[df['unit_price'] > Decimal('80')]

print(expensive.sort_values('unit_price', ascending=False)[['product_name', 'unit_price']])
```

```
               product_name unit_price
37            Côte de Blaye     263.50
28  Thüringer Rostbratwurst     123.79
8           Mishi Kobe Niku      97.00
19   Sir Rodney's Marmalade      81.00
```

### Watch out: some methods return floats

Some Pandas methods quietly convert the values to floats:

```python
print(df['unit_price'].mean())
print(df['unit_price'].sum() / len(df))
```

```
28.866363636363637
28.86636363636363636363636364
```

`mean()` returns a float. If you need an exact average, divide the sum by the
count yourself.

Also, `describe()` treats an `object` column as text. It shows `count`,
`unique`, `top`, and `freq` instead of the mean and percentiles.

### Convert back to float for statistics and charts

Statistics and charts do not need cent precision. Convert the column to
`float` first:

```python
prices = df['unit_price'].astype(float)

print(prices.describe())
```

### Save to CSV

`to_csv` writes `Decimal` values as text, exactly as they are:

```python
df.to_csv('products_new.csv', index=False)
```

```
id,product_name,category,unit_price,units_in_stock,new_price,stock_value
1,Chai,Beverages,18.00,39,20.34,702.00
2,Chang,Beverages,19.00,17,21.47,323.00
...
```

When you read the file again, use `converters` again. Otherwise the money
columns are loaded as floats.

> **Performance note:** an `object` column of `Decimal` values is slower than
> a `float64` column. For thousands of rows you will not notice. For millions,
> a common alternative is to store money in **cents as whole numbers**
> (`int64`): 18.00 becomes 1800.

## Exercises

1. Start with `Decimal('0')` and add `Decimal('0.1')` ten times in a loop.
   Is the result exactly `1`? What happens if you add the float `0.1` instead?
2. Round `Decimal('3.14159')` to three decimal places with `ROUND_DOWN` and
   `ROUND_UP`.
3. Add a 10 % discount to the invoice from Step 8. Round the discount to cents.
4. Load `data/products.csv` with `Decimal` prices. Find the category with the
   highest average price. Calculate the average exactly with `sum` and `len`.
5. Add a column `price_cents` with the price in cents as an integer.
   Hint: `(x * 100).to_integral_value()` and `astype(int)`.

## Quick summary

- Floats are stored in binary, so values like `0.1` are only approximations.
- Use `Decimal` for money and other exact decimal calculations.
- Create `Decimal` values from **strings**: `Decimal('0.1')`, not
  `Decimal(0.1)`.
- Do not mix `Decimal` and `float`. Python raises a `TypeError`.
- Round to cents with `quantize(Decimal('0.01'), rounding=...)`.
- The default rounding is `ROUND_HALF_EVEN` (banker's rounding). Invoices
  often need `ROUND_HALF_UP`; use `ROUND_CEILING` / `ROUND_FLOOR` for "always
  up" / "always down" on the number line.
- The default precision is 28 significant digits. Change it with
  `getcontext().prec` or temporarily with `localcontext()`.
- For exact fractions such as 1/3, use `Fraction`.
- In Pandas, load money columns with `converters={'column': Decimal}`. Use
  `map` for `quantize`. Be careful with `mean()`, which returns a float.
