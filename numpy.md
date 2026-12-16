# NumPy

NumPy (short for *Numerical Python*) is the fundamental package for working  
with numbers in Python. It gives us one new thing: the **array** — a fast,  
compact container for many numbers at once — together with hundreds of  
mathematical functions that work on whole arrays in a single step.  

In this chapter we go slowly, one idea at a time. Every example is short,  
so type it in, run it and look at the output.  


## Why do we need NumPy?

Python lists are great, but they were not designed for number crunching.  
Imagine we have the prices of five products and want to add 20 % VAT.  

With a plain list, we must write a loop:

```python
prices = [10, 25, 4, 60, 15]

with_vat = []
for p in prices:
    with_vat.append(p * 1.2)

print(with_vat)
```

With NumPy, we simply say what we want — for the whole array at once:

```python
import numpy as np

prices = np.array([10, 25, 4, 60, 15])
print(prices * 1.2)
```

```
[12.  30.   4.8 72.  18. ]
```

No loop. The multiplication is applied to every element automatically.  
This style is called **vectorization** and it is the heart of NumPy.  

NumPy gives us three main benefits:

- **Speed** — the work is done in compiled C code, often 10–100× faster  
  than a Python loop
- **Less code** — one line instead of a loop; the code reads like math
- **Less memory** — numbers are stored tightly side by side, not as  
  separate Python objects

## Where is NumPy used?

Almost everywhere in data work, often without you noticing it:

- **Data analysis** — Pandas is built on top of NumPy; every DataFrame  
  column is a NumPy array inside
- **Charts** — Matplotlib and Seaborn accept and use NumPy arrays
- **Statistics** — means, medians, deviations, random sampling
- **Machine learning** — scikit-learn, TensorFlow and PyTorch all speak  
  "arrays"
- **Science and engineering** — signals, physics simulations, images  
  (a photo is just a big array of pixel numbers)
- **Finance** — returns, moving averages, risk calculations

> [!NOTE]
> Today, NumPy is mostly used *indirectly*. As data analysts, we spend  
> most of our time in higher-level libraries such as Pandas, Matplotlib  
> or scikit-learn, and they do the NumPy work for us under the hood.  
> We rarely build whole programs in pure NumPy. Still, NumPy keeps  
> showing through: a Pandas column is an array, functions return arrays,  
> and ideas like vectorization, `dtype`, `axis` and boolean masks work  
> the same way everywhere.

Learning NumPy basics therefore makes the rest of the data-analysis  
toolbox much easier to understand.


## Installation

NumPy is not part of the standard library. We install it with `pip`:

```
pip install numpy
```

By convention, NumPy is always imported under the short name `np`:

```python
import numpy as np
```

You will see `np.` in practically every example on the internet.


## Our first array

An array is created from a regular Python list with `np.array`.

```python
import numpy as np

temps = np.array([18, 21, 19, 24, 22, 17, 20])

print(temps)
print(type(temps))
```

```
[18 21 19 24 22 17 20]
<class 'numpy.ndarray'>
```

Notice that an array is printed without commas. The type is `ndarray`,  
which stands for *n-dimensional array*.  

An array has a few useful attributes that describe it:

```python
import numpy as np

temps = np.array([18, 21, 19, 24, 22, 17, 20])

print(temps.size)    # number of elements
print(temps.ndim)    # number of dimensions
print(temps.shape)   # size in each dimension
print(temps.dtype)   # type of the elements
```

```
7
1
(7,)
int64
```

## Arrays vs lists

Arrays look like lists, but they behave differently in two important ways.  

**1. All elements have the same type.** If we mix integers and floats,  
NumPy converts everything to floats.

```python
import numpy as np

a = np.array([1, 2, 3.5])
print(a)
print(a.dtype)
```

```
[1.  2.  3.5]
float64
```

**2. Math operators work element by element.** Compare the same  
operations on a list and on an array:

```python
import numpy as np

vals = [1, 2, 3, 4, 5]
nvals = np.array([1, 2, 3, 4, 5])

print(vals * 2)      # the list is repeated twice
print(nvals * 2)     # every number is doubled

# print(vals + 1)    # TypeError: a list and a number cannot be added
print(nvals + 1)     # 1 is added to every number
```

```
[1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
[ 2  4  6  8 10]
[2 3 4 5 6]
```

Many things still work the same, for example `len` and indexing:

```python
import numpy as np

nvals = np.array([1, 2, 3, 4, 5])

print(len(nvals))
print(nvals[0])
```

> [!NOTE]
> Arrays have a fixed size. Unlike a list, there is no `append` method  
> that grows the array in place. Functions such as `np.append` create  
> a brand new array instead.


## Is it really faster?

Let's measure it. We sum the squares of one million numbers, first with  
a list, then with an array.

```python
import time
import numpy as np

n = 1_000_000

nums = list(range(n))
start = time.perf_counter()
total = sum(x * x for x in nums)
print(f"list:  {time.perf_counter() - start:.4f} s")

arr = np.arange(n)
start = time.perf_counter()
total = np.sum(arr * arr)
print(f"numpy: {time.perf_counter() - start:.4f} s")
```

The exact numbers depend on your computer, but NumPy is typically  
dozens of times faster. With millions of rows, this makes the difference  
between waiting seconds and waiting minutes.


## Creating arrays

Typing values by hand is fine for small examples. NumPy can also generate  
arrays for us.

### Zeros and ones

```python
import numpy as np

print(np.zeros(5))
print(np.ones(5))
print(np.full(5, 7))
```

```
[0. 0. 0. 0. 0.]
[1. 1. 1. 1. 1.]
[7 7 7 7 7]
```

These are handy as a starting point that we fill in later.

### The arange function

`np.arange` works like Python's `range`, but returns an array.

    np.arange(start, stop, step)

The `stop` value is not included.

```python
import numpy as np

print(np.arange(6))
print(np.arange(1, 11))
print(np.arange(0, 100, 10))
print(np.arange(-10, 10, 2))
```

```
[0 1 2 3 4 5]
[ 1  2  3  4  5  6  7  8  9 10]
[ 0 10 20 30 40 50 60 70 80 90]
[-10  -8  -6  -4  -2   0   2   4   6   8]
```

### The linspace function

`np.linspace` is similar, but instead of the step we say **how many**  
numbers we want. The `stop` value is included.

    np.linspace(start, stop, count)

```python
import numpy as np

print(np.linspace(0, 1, 5))
print(np.linspace(0, 100, 11))
```

```
[0.   0.25 0.5  0.75 1.  ]
[  0.  10.  20.  30.  40.  50.  60.  70.  80.  90. 100.]
```

Use `arange` when you know the step, `linspace` when you know  
the number of points (typical when drawing smooth charts).

### Random numbers

The `np.random` module generates random data — perfect for practice  
and simulations.

```python
import numpy as np

rng = np.random.default_rng()

print(rng.random(5))                # 5 floats between 0 and 1
print(rng.integers(1, 7, size=10))  # 10 dice rolls (7 is excluded)
```

Each run prints different numbers. If you want the same "random"  
numbers every time (useful for teaching or testing), pass a seed:  
`np.random.default_rng(42)`.

> [!NOTE]
> In older code you will often see `np.random.rand` and  
> `np.random.randint`. They still work, but `default_rng` is the  
> recommended modern way.


## Math on whole arrays

Arithmetic between an array and a number applies to every element.

```python
import numpy as np

celsius = np.array([-5, 0, 12, 21, 30])
fahrenheit = celsius * 9 / 5 + 32

print(fahrenheit)
```

```
[23.  32.  53.6 69.8 86. ]
```

Arithmetic between two arrays of the same size works element by element —  
the first with the first, the second with the second, and so on.

```python
import numpy as np

prices = np.array([2.5, 1.2, 4.0, 0.8])
quantities = np.array([3, 10, 1, 6])

line_totals = prices * quantities
print(line_totals)
print("Total to pay:", line_totals.sum())
```

```
[ 7.5 12.   4.   4.8]
Total to pay: 28.3
```

NumPy also has many mathematical functions that work on every element:

```python
import numpy as np

a = np.array([1, 4, 9, 16, 25])

print(np.sqrt(a))
print(np.round(np.sqrt(a) / 3, 2))
```

```
[1. 2. 3. 4. 5.]
[0.33 0.67 1.   1.33 1.67]
```


## Statistics in one line

This is where NumPy shines for data analysts. Here are the points  
students got in a test:

```python
import numpy as np

scores = np.array([72, 85, 90, 66, 85, 98, 54, 77])

print("Count:   ", scores.size)
print("Sum:     ", scores.sum())
print("Minimum: ", scores.min())
print("Maximum: ", scores.max())
print("Mean:    ", scores.mean())
print("Median:  ", np.median(scores))
print("Std dev: ", scores.std().round(2))
```

```
Count:    8
Sum:      627
Minimum:  54
Maximum:  98
Mean:     78.375
Median:   81.0
Std dev:  13.22
```

- the **mean** is the average value
- the **median** is the middle value when the data is sorted; it is not  
  pulled away by a few extreme values
- the **standard deviation** says how much the values are spread around  
  the mean

We can also ask *where* the extreme is, with `argmax` and `argmin`.  
They return the position (index), not the value.

```python
import numpy as np

days = np.array(['Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
visitors = np.array([120, 95, 180, 140, 210])

best = visitors.argmax()
print("Busiest day:", days[best], "with", visitors[best], "visitors")
```

```
Busiest day: Fri with 210 visitors
```


## Indexing and slicing

Getting elements out of a one-dimensional array works just like with lists.

```python
import numpy as np

a = np.arange(10, 20)
print(a)

print(a[0])      # first element
print(a[2])      # third element
print(a[-1])     # last element
print(a[2:5])    # elements 2, 3 and 4
print(a[:3])     # first three
print(a[::2])    # every second element
```

```
[10 11 12 13 14 15 16 17 18 19]
10
12
19
[12 13 14]
[10 11 12]
[10 12 14 16 18]
```


## Filtering

Filtering is one of the most useful NumPy features. First, let's see  
what happens when we compare an array with a number:

```python
import numpy as np

a = np.array([-3, -2, 0, 1, -4, 2, 5, 7])

print(a > 0)
```

```
[False False False  True False  True  True  True]
```

We get an array of `True`/`False` values — one answer for every element.  
This is called a **boolean mask**. When we put the mask inside square  
brackets, we keep only the elements marked `True`:

```python
import numpy as np

a = np.array([-3, -2, 0, 1, -4, 2, 5, 7])

print(a[a > 0])
print(a[a < 0])
```

```
[1 2 5 7]
[-3 -2 -4]
```

A practical example — which students passed the test (60 points or more)?

```python
import numpy as np

scores = np.array([72, 85, 90, 45, 85, 98, 54, 77])

passed = scores[scores >= 60]

print("Passing scores:", passed)
print("Number passed:", passed.size)
print("Number passed:", np.sum(scores >= 60))
```

```
Passing scores: [72 85 90 85 98 77]
Number passed: 6
Number passed: 6
```

The last line uses a neat trick: `True` counts as 1 and `False` as 0,  
so summing a mask counts the matching elements.  

Conditions can be combined with `&` (and) and `|` (or). Each condition  
must be in parentheses.

```python
import numpy as np

scores = np.array([72, 85, 90, 45, 85, 98, 54, 77])

print(scores[(scores >= 70) & (scores < 90)])
```

```
[72 85 85 77]
```


## Two-dimensional arrays (matrices)

So far our arrays were a single row of numbers. Real data is often  
a **table** — rows and columns. In NumPy, a table is a two-dimensional  
array, created from a list of lists.

```python
import numpy as np

# rows = 3 shops, columns = 4 quarters of the year
sales = np.array([
    [120, 135, 150, 170],
    [ 80,  95,  90, 110],
    [200, 210, 190, 230],
])

print(sales)
print(sales.shape)
print(sales.ndim)
```

```
[[120 135 150 170]
 [ 80  95  90 110]
 [200 210 190 230]]
(3, 4)
2
```

The shape `(3, 4)` means 3 rows and 4 columns.

### Picking elements, rows and columns

In a 2D array we give two indexes: `[row, column]`.

```python
import numpy as np

sales = np.array([
    [120, 135, 150, 170],
    [ 80,  95,  90, 110],
    [200, 210, 190, 230],
])

print(sales[0, 0])    # first shop, first quarter
print(sales[2, -1])   # third shop, last quarter

print(sales[1])       # the whole second row
print(sales[:, 0])    # the whole first column
```

```
120
230
[ 80  95  90 110]
[120  80 200]
```

The colon `:` means "all of them". So `sales[:, 0]` reads as  
*all rows, column 0*.

### Changing the shape

The `reshape` method arranges the same numbers into a different shape.  
The total number of elements must stay the same.

```python
import numpy as np

a = np.arange(1, 13)
print(a)

print(a.reshape(3, 4))
print(a.reshape(4, 3))
```

```
[ 1  2  3  4  5  6  7  8  9 10 11 12]
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]
[[ 1  2  3]
 [ 4  5  6]
 [ 7  8  9]
 [10 11 12]]
```

`np.zeros`, `np.ones` and `np.full` can create 2D arrays too — just pass  
the shape as a tuple, for example `np.zeros((3, 4))`.


## Summation along an axis

With a table, we often want totals per row or per column. This is what  
the `axis` parameter is for.

- `axis=0` — go **down** the rows, giving one result per column
- `axis=1` — go **across** the columns, giving one result per row

```python
import numpy as np

x = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])

print(np.sum(x))           # everything
print(np.sum(x, axis=0))   # column totals
print(np.sum(x, axis=1))   # row totals
```

```
45
[12 15 18]
[ 6 15 24]
```

The same `axis` parameter works with `mean`, `median`, `min`, `max`  
and other statistical functions.

```python
import numpy as np

# rows = students, columns = math, physics, chemistry
grades = np.array([
    [30, 65, 70],
    [80, 95, 20],
    [40, 90, 60],
])

print("Average per subject:", grades.mean(axis=0))
print("Average per student:", grades.mean(axis=1).round(1))
print("Best in each subject:", grades.max(axis=0))
```

```
Average per subject: [50.         83.33333333 50.        ]
Average per student: [55.  65.  63.3]
Best in each subject: [80 95 70]
```


## Math between two tables

Two arrays of the same shape can be added, subtracted, multiplied  
and divided element by element.

```python
import numpy as np

# units sold: rows = shops, columns = products
january = np.array([[10, 4, 7], [3, 8, 5]])
february = np.array([[12, 6, 2], [9, 8, 4]])

print("Total:\n", january + february)
print("Change:\n", february - january)
```

```
Total:
 [[22 10  9]
 [12 16  9]]
Change:
 [[ 2  2 -5]
 [ 6  0 -1]]
```

NumPy also has named functions for the same operations: `np.add`,  
`np.subtract`, `np.multiply` and `np.divide`.


## The dtype

Every array has a `dtype` — the data type of its elements. NumPy picks  
one automatically, based on the values we give it.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([1.0, 2.5, 3.0])
c = np.array([True, False, True])

print(a.dtype)
print(b.dtype)
print(c.dtype)
```

```
int64
float64
bool
```

The most common ones are `int64` (whole numbers), `float64` (decimal  
numbers) and `bool` (`True`/`False`). We can also choose the type  
ourselves with the `dtype` parameter, or convert with `astype`:

```python
import numpy as np

a = np.array([1, 2, 3], dtype=np.float64)
print(a)

b = np.array([1.7, 2.2, 3.9])
print(b.astype(int))   # the decimal part is cut off, not rounded
```

```
[1. 2. 3.]
[1 2 3]
```

> [!NOTE]
> The default integer type is `int64` on most systems. On Windows with  
> NumPy older than 2.0, it was `int32`.


## Practical example: monthly sales

Let's put everything together. We have a `sales.csv` file with sales  
of three products for each month of the year.

```
Month,Product_A,Product_B,Product_C
January,100,150,200
February,200,250,300
March,300,350,400
April,400,450,500
May,500,550,600
June,600,650,700
July,700,750,800
August,800,850,900
September,900,950,1000
October,1000,1050,1100
November,1100,1150,1200
December,1200,1250,1300
```

We read the file with the `csv` module, turn the numbers into a 2D array  
and let NumPy calculate the totals.

```python
import csv
import numpy as np

months = []
rows = []

with open('sales.csv', 'r') as f:
    reader = csv.reader(f)
    header = next(reader)          # the first row with column names
    products = header[1:]          # skip the 'Month' column

    for row in reader:
        months.append(row[0])
        rows.append([int(x) for x in row[1:]])

sales = np.array(rows)
print("Shape:", sales.shape)       # 12 months x 3 products

# totals for each product (down the rows)
per_product = sales.sum(axis=0)

print("\nTotal sales per product:")
for product, total in zip(products, per_product):
    print(f"{product}: {total}")

# totals for each month (across the columns)
per_month = sales.sum(axis=1)

print("\nTotal sales per month:")
for month, total in zip(months, per_month):
    print(f"{month}: {total}")

# the best month
best = per_month.argmax()
print(f"\nBest month: {months[best]} ({per_month[best]})")

# months with total sales above 2000
print("Strong months:", np.array(months)[per_month > 2000])
```

The output (shortened):

```
Shape: (12, 3)

Total sales per product:
Product_A: 7800
Product_B: 8400
Product_C: 9000

Total sales per month:
January: 450
February: 750
...
December: 3750

Best month: December (3750)
Strong months: ['July' 'August' 'September' 'October' 'November' 'December']
```

> [!TIP]
> For CSV files, NumPy also offers `np.loadtxt` and `np.genfromtxt`,  
> and in practice we would usually use Pandas. Reading the file by hand  
> here shows clearly how a table of numbers becomes an array.


## Fun example: rolling dice

Random numbers and vectorization make simulations easy. Let's roll two  
dice ten thousand times and see how often each sum appears.

```python
import numpy as np

rng = np.random.default_rng(1)

die1 = rng.integers(1, 7, size=10_000)
die2 = rng.integers(1, 7, size=10_000)
total = die1 + die2

print("First rolls:", total[:10])
print("Average sum:", total.mean())
print("Sixes on both dice:", np.sum((die1 == 6) & (die2 == 6)))

values, counts = np.unique(total, return_counts=True)
for v, c in zip(values, counts):
    print(f"{v:2}: {'#' * (c // 50)}")
```

The bars show that 7 is the most common sum, and 2 and 12 are the  
rarest — just as probability theory predicts. Ten thousand rolls took  
three lines of code and no loop.


## NumPy with Matplotlib

Matplotlib takes NumPy arrays directly. With `linspace` we generate  
many x values and calculate y for all of them at once.

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 200)
y = np.sin(x)

plt.plot(x, y)
plt.title('Sine wave')
plt.xlabel('x')
plt.ylabel('sin(x)')
plt.grid(True)
plt.savefig('sine.png')
```

The script saves the chart to the `sine.png` file. 200 points are enough  
for the curve to look smooth.


## NumPy with Pandas

Pandas is built on NumPy. Every column of a DataFrame holds a NumPy  
array, and NumPy functions can be applied to columns directly.

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    'city': ['Bratislava', 'Kosice', 'Zilina', 'Nitra'],
    'temp_c': [21.5, 19.0, 17.5, 22.0],
})

# a column converted to a plain NumPy array
print(df['temp_c'].to_numpy())

# NumPy math on a whole column
df['temp_f'] = df['temp_c'] * 9 / 5 + 32

# np.where: choose a value based on a condition
df['weather'] = np.where(df['temp_c'] >= 20, 'warm', 'cool')

print(df)
```

```
[21.5 19.  17.5 22. ]
         city  temp_c  temp_f weather
0  Bratislava    21.5    70.7    warm
1      Kosice    19.0    66.2    cool
2      Zilina    17.5    63.5    cool
3       Nitra    22.0    71.6    warm
```

`np.where(condition, a, b)` returns `a` where the condition is `True`  
and `b` elsewhere. It is a fast, vectorized replacement for an  
`if`/`else` inside a loop.


## Summary

- NumPy adds the **array** — a fast container for numbers of one type
- operations apply to **all elements at once**, no loops needed
- arrays are created with `np.array`, `np.arange`, `np.linspace`,  
  `np.zeros` or random generators
- statistics are one-liners: `sum`, `mean`, `median`, `std`, `min`, `max`
- **boolean masks** filter data: `a[a > 0]`
- 2D arrays represent tables; `axis=0` works down columns,  
  `axis=1` across rows
- NumPy is the foundation of Pandas, Matplotlib and most of the Python  
  data world
