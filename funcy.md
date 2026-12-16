# funcy  

**funcy** is a Python library with many small, handy functions for working with  
collections (lists, tuples, dictionaries, iterators) and functions. It brings  
ideas from *functional programming* to everyday Python in a very practical way.  

You already know how to write loops like `for item in items: ...`. Many funcy  
functions do common loop tasks in one short, readable line: filtering a list,  
transforming every item, removing duplicates, flattening nested lists, grouping  
dictionaries, composing functions, and more.  

This guide is for beginners. We start with small examples and explain each step.  
You can copy any code block, run it as a normal Python script, and change the  
data to see what happens.  

## Install funcy  

You can install the library with `pip`:  

```bash  
pip install funcy  
```  

The examples in this guide were tested with funcy 2.1.  

## Before we start: lambdas and iterators  

Two ideas appear in almost every example below, so let us review them quickly.  

### Lambda functions  

A **lambda** is a short, anonymous function. It is useful when you need a tiny  
function for one call and do not want to write a full `def` block.  

```python  
# A normal function  
def square(x):  
    return x * x  

# The same function written as a lambda  
square_lambda = lambda x: x * x  

print(square(4))         # 16  
print(square_lambda(4))  # 16  
```  

In this guide we often pass a lambda directly to funcy, for example  
`lambda e: e > 0`. Read it as: "given `e`, return whether `e` is greater than  
zero".  

### Iterators  

Some functions return an **iterator**: an object that produces items one by one,  
only when you ask for them. If you print an iterator directly, Python shows  
something like `<filter object at 0x...>` instead of the values.  

```python  
numbers = [1, -2, 3, -4]  

result = filter(lambda n: n > 0, numbers)  
print(result)        # <filter object at 0x...>  
print(list(result))  # [1, 3]  
```  

Wrapping the result in `list(...)` asks the iterator for all its items and puts  
them into a list so you can see them.  

> **Rule of thumb:** if a funcy result looks like `<generator object ...>` or  
> `<filter object ...>`, call `list(...)` on it to view the values. Some funcy  
> functions such as `lmap`, `lfilter`, and `take` already return a list.  

An iterator can be used only once. After you convert it to a list or loop over  
it, it is "used up". That is normal and saves memory with large data.  

## Filtering with filter and lfilter  

`filter(predicate, seq)` keeps only the items for which `predicate(item)` is  
true. The predicate is a function that returns `True` or `False`.  

```python  
from funcy import filter  

vals = [1, -3, 4, 0, -9, 11, 5, -6]  

filtered = filter(lambda e: e > 0, vals)  
print(list(filtered))  # [1, 4, 11, 5]  


words = ['key', 'eye', 'norm', 'atom', 'rock', 'water']  

filtered = filter(lambda e: len(e) == 3, words)  
print(list(filtered))  # ['key', 'eye']  
```  

What happens step by step:  

1. `filter` takes each item from `vals`: `1`, `-3`, `4`, and so on.  
2. For each item it calls `lambda e: e > 0`.  
3. If the lambda returns `True`, the item is kept; otherwise it is skipped.  
4. `filter` returns an iterator, so we use `list(...)` to print the result.  

`lfilter` does the same job but returns a list directly. The letter "l" stands  
for "list". Use `lfilter` when you need a list, and `filter` when you just want  
to loop over the results or pass them to another function.  

```python  
from funcy import lfilter  

vals = [1, -3, 4, 0, -9, 11, 5, -6]  

print(lfilter(lambda e: e > 0, vals))  # [1, 4, 11, 5]  
```  

> **Note:** funcy's `filter` is an extended version of Python's built-in  
> `filter`. With a lambda or a normal function it behaves the same way.  

## Transforming items with map and lmap  

`map(function, seq)` applies `function` to every item of `seq`. It returns an  
iterator. `lmap` is a convenience for `list(map(...))` and returns a list  
immediately.  

```python  
from funcy import map, lmap  

vals = [2, 4, 6]  

res = map(lambda x: x * 2, vals)  
print(list(res))  # [4, 8, 12]  

res = lmap(lambda x: x * 2, vals)  
print(res)        # [4, 8, 12]  
```  

You can also pass several sequences at once. The lambda then receives one item  
from each sequence, just like in `zip` or Python's built-in `map`. The result  
stops at the end of the shortest sequence.  

```python  
from funcy import lmap  

prices = [10, 20, 30]  
quantities = [2, 3, 1]  

totals = lmap(lambda price, quantity: price * quantity, prices, quantities)  
print(totals)  # [20, 60, 30]  
```  

When should you use `map` and when `lmap`? Use `lmap` if you need a list (for  
example, to print it, index it, or take `len`). Use `map` if the data might be  
large or you pass the result into another iterator function.  

## Removing duplicates with distinct  

`distinct(seq)` removes duplicate items and keeps the order of the first  
occurrence. It returns a generator (a lazy iterator), so wrap it in `list(...)`  
to see the result.  

```python  
from funcy import distinct  

words = ['sky', 'war', 'water', 'war', 'sky', 'cup', 'cup', 'atom']  

unique = distinct(words)  
print(list(unique))  # ['sky', 'war', 'water', 'cup', 'atom']  
```  

The first `'sky'` is kept; the second `'sky'` is skipped. The same happens for  
`'war'` and `'cup'`. Unlike using `set(words)`, `distinct` preserves the  
original order.  

For a case-insensitive comparison, pass a `key` function. `distinct` uses the  
key value to decide whether an item was already seen, but still returns the  
original item.  

```python  
from funcy import distinct  

fruits = ['Apple', 'apple', 'Banana', 'banana', 'Cherry']  

print(list(distinct(fruits)))                  # ['Apple', 'apple', 'Banana', 'banana', 'Cherry']  
print(list(distinct(fruits, key=str.lower)))   # ['Apple', 'Banana', 'Cherry']  
```  

`key=str.lower` converts each word to lowercase only for comparison, so  
`'Apple'` and `'apple'` count as the same fruit.  

## Flattening nested lists with flatten  

`flatten(seq)` turns a list of lists (or deeper nesting) into one flat sequence.  
Like `distinct`, it returns a lazy generator, so use `list(...)` to view it.  

```python  
from funcy import flatten  

nested_list = [[1, 2], [3, 4], [5]]  
flat_list = flatten(nested_list)  
print(list(flat_list))  # [1, 2, 3, 4, 5]  
```  

It also works with deeper nesting and with tuples inside lists:  

```python  
from funcy import flatten  

nested = [1, [2, 3], [4, [5, 6]], (7, 8)]  
print(list(flatten(nested)))  # [1, 2, 3, 4, 5, 6, 7, 8]  
```  

Each inner container is unpacked, and unpacking continues until the items are  
plain values.  

## Filtering dictionaries: select_keys and select_values  

Dictionaries have keys and values. Sometimes you want to keep only some entries  
based on their key, and sometimes based on their value. funcy gives us two small  
helpers for this.  

`select_values(predicate, dictionary)` keeps the entries where  
`predicate(value)` is true. `select_keys(predicate, dictionary)` keeps the  
entries where `predicate(key)` is true. Both return a normal dictionary.  

```python  
from funcy import select_keys, select_values  

animals = {  
    'donkeys': 3,  
    'horses': 2,  
    'chickens': 15,  
    'dogs': 2,  
    'cats': 5,  
    'elephants': 2,  
}  

# Keep animals with more than 2 of them  
res = select_values(lambda value: value > 2, animals)  
print(res)  # {'donkeys': 3, 'chickens': 15, 'cats': 5}  

# Keep animals whose name starts with "do"  
res = select_keys(lambda key: key.startswith('do'), animals)  
print(res)  # {'donkeys': 3, 'dogs': 2}  
```  

Notice that the lambda for `select_values` receives a **value** (a number),  
while the lambda for `select_keys` receives a **key** (a string). The original  
`animals` dictionary is not changed.  

Without funcy, you could write the same logic with a dictionary comprehension  
or with `filter`:  

```python  
animals = {  
    'donkeys': 3,  
    'horses': 2,  
    'chickens': 15,  
    'dogs': 2,  
    'cats': 5,  
    'elephants': 2,  
}  

# Standard approach using a dictionary comprehension  
more_than_two = {name: count for name, count in animals.items() if count > 2}  
print(more_than_two)  # {'donkeys': 3, 'chickens': 15, 'cats': 5}  

do_animals = {name: count for name, count in animals.items() if name.startswith('do')}  
print(do_animals)     # {'donkeys': 3, 'dogs': 2}  
```  

Both ways are correct. The funcy versions are shorter when the condition is  
simple, and they read nicely from left to right.  

## Picking and removing dictionary keys: project and omit  

Sometimes you need only a few keys from a dictionary, or you want everything  
except a few keys. `project` keeps only the listed keys, and `omit` removes the  
listed keys. Both return a new dictionary.  

```python  
from funcy import omit, project  

car = {  
    'brand': 'Toyota',  
    'model': 'Corolla',  
    'year': 2020,  
    'color': 'blue',  
}  

# Keep only these keys  
print(project(car, ['brand', 'model']))  
# {'brand': 'Toyota', 'model': 'Corolla'}  

# Remove these keys, keep the rest  
print(omit(car, ['year', 'color']))  
# {'brand': 'Toyota', 'model': 'Corolla'}  
```  

Keys in `project` that do not exist in the dictionary are simply ignored. The  
original `car` dictionary stays unchanged.  

### Merging dictionaries with merge  

`merge` combines several dictionaries into one. If two dictionaries contain the  
same key, the value from the later dictionary wins.  

```python  
from funcy import merge  

defaults = {'color': 'white', 'size': 'M'}  
order = {'size': 'L', 'quantity': 2}  

settings = merge(defaults, order)  
print(settings)  # {'color': 'white', 'size': 'L', 'quantity': 2}  
```  

Here `size` becomes `'L'` because `order` comes after `defaults`. This is a  
simple way to combine default settings with user choices.  

## Function composition: compose and rcompose  

Function composition means combining several small functions into one new  
function. Instead of calling `cube(increment(square(5)))` by hand, we create a  
reusable chain.  

```python  
from funcy import compose, rcompose  


def square(x):  
    return x * x  


def increment(x):  
    return x + 1  


def cube(x):  
    return x * x * x  


val = 5  

# rcompose runs functions from left to right:  
# square -> increment -> cube  
fchain = rcompose(square, increment, cube)  
print(fchain(val))                    # 17576  
print(cube(increment(square(val))))   # 17576  

print('---------------------------------------------')  

# compose runs functions from right to left:  
# cube -> increment -> square  
fchain = compose(square, increment, cube)  
print(fchain(val))                    # 15876  
print(square(increment(cube(val))))   # 15876  
```  

The order is the only difference:  

- `rcompose(square, increment, cube)(5)`:  
  `5` -> `square` gives `25` -> `increment` gives `26` -> `cube` gives `17576`.  
- `compose(square, increment, cube)(5)`:  
  `5` -> `cube` gives `125` -> `increment` gives `126` -> `square` gives `15876`.  

Think of `compose` as the mathematical notation `f(g(x))`: the innermost  
(rightmost) function runs first. `rcompose` is the reverse order, which is often  
easier to read when you think of a data pipeline: first do this, then that.  

## Picking one item with nth  

`nth(n, seq)` returns the item at position `n`. Like Python lists, counting  
starts at `0`. If there is no such item, `nth` returns `None` instead of raising  
an error.  

```python  
from funcy import nth  

words = ['alpha', 'beta', 'gamma', 'delta']  

print(nth(0, words))   # alpha  
print(nth(2, words))   # gamma  
print(nth(10, words))  # None  
```  

The nice part is that `nth` also works with iterators and generators, which do  
not support the `seq[n]` indexing syntax.  

```python  
from funcy import nth  

numbers = iter([10, 20, 30, 40])  
print(nth(2, numbers))  # 30  

squares = (n * n for n in range(10))  
print(nth(4, squares))  # 16  
```  

On an iterator, `nth` steps through the items until it reaches position `n`.  
Remember that the iterator is consumed along the way.  

## Infinite and repeated sequences: cycle, repeatedly, and take  

Some funcy functions create **lazy infinite iterators**: they can produce items  
forever and do not use much memory because values are created only when needed.  
To use one safely, limit it with `take(n, seq)`, which returns a list of the  
first `n` items.  

`cycle(seq)` repeats a sequence over and over:  

```python  
from funcy import cycle, take  

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']  

print(take(10, cycle(days)))  
# ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun', 'Mon', 'Tue', 'Wed']  
```  

`repeatedly(function)` calls a function with no arguments over and over:  

```python  
import random  

from funcy import repeatedly, take  

random.seed(42)  # make the random numbers repeatable for this example  

rolls = take(5, repeatedly(lambda: random.randint(1, 6)))  
print(rolls)  # five dice rolls, for example [6, 1, 1, 6, 3]  
```  

Without `take`, `repeatedly` would keep calling the lambda forever. `take`  
stops after 5 results and returns them as a list.  

### Deck of cards  

Let us put some of these tools together and build a standard 52-card deck. Every  
suit must be paired with every value, so we use `itertools.product`, which  
creates all combinations. Then `lmap` joins the suit symbol and the value into  
strings such as `'♠2'`.  

```python  
from itertools import product  

from funcy import lmap  

suits = ["♠", "♥", "♦", "♣"]  
values = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]  

# product creates every suit + value pair: 4 * 13 = 52 pairs  
pairs = product(suits, values)  

# Join each pair like ('♠', '2') into '♠2'  
deck = lmap(lambda pair: pair[0] + pair[1], pairs)  

print(len(deck))   # 52  
print(deck[:5])    # ['♠2', '♠3', '♠4', '♠5', '♠6']  
print(deck[-1])    # '♣A'  
```  

> **A common mistake:** cycling `values` and `suits` separately and using `zip`  
> does not build a real deck. The two cycles have different lengths (13 and 4),  
> so they go out of sync, and each suit gets only 4 cards instead of 13. Use  
> `product` when you need every combination of two collections.  

## Splitting into groups: partition and chunks  

`partition(size, seq)` and `chunks(size, seq)` split a sequence into smaller  
lists of a given size. They return lazy iterators, so wrap them in `list(...)`  
to see all the groups.  

The difference is what happens with the incomplete last group:  

- `partition` drops the leftover items.  
- `chunks` keeps the leftover items as a shorter final group.  

```python  
from funcy import chunks, partition  

numbers = [1, 2, 3, 4, 5, 6, 7]  

print(list(partition(3, numbers)))  # [[1, 2, 3], [4, 5, 6]]  
print(list(chunks(3, numbers)))     # [[1, 2, 3], [4, 5, 6], [7]]  
```  

This is very useful when sending data in batches (for example, 100 items at a  
time) or when arranging items into rows.  

## Grouping items with group_by  

`group_by(key_function, seq)` groups items into a dictionary: the key function  
computes a group name for each item, and the result maps each group name to a  
list of items in that group.  

A very simple example: group words by their first letter.  

```python  
from funcy import group_by  

words = ['apple', 'apricot', 'banana', 'blueberry', 'cherry']  

grouped = group_by(lambda word: word[0], words)  

for letter, group in grouped.items():  
    print(letter, group)  
```  

Output:  

```text  
a ['apple', 'apricot']  
b ['banana', 'blueberry']  
c ['cherry']  
```  

Important: `group_by` checks every item and puts items with the same key  
together, no matter where they appear in the input. **You do not need to sort  
the data first.** (This is different from `itertools.groupby`, which only groups  
neighbouring items.)  

> **Technical note:** `group_by` returns a `defaultdict(list)`. It works like a  
> normal dictionary, so you can use `grouped['a']`, `.items()`, `.keys()`, and  
> so on.  

### Grouping dictionaries by a field  

A common real-world task: we have a list of dictionaries and want to group them  
by one field, such as `occupation`.  

```python  
from funcy import group_by  

users = [  
    {'first_name': 'John', 'last_name': 'Doe', 'occupation': 'gardener'},  
    {'first_name': 'Roger', 'last_name': 'Roe', 'occupation': 'driver'},  
    {'first_name': 'Adam', 'last_name': 'Novak', 'occupation': 'teacher'},  
    {'first_name': 'Paul', 'last_name': 'Novak', 'occupation': 'programmer'},  
    {'first_name': 'Roman', 'last_name': 'Meszaros', 'occupation': 'programmer'},  
    {'first_name': 'Tomas', 'last_name': 'Bruzik', 'occupation': 'driver'},  
]  

grouped = group_by(lambda user: user['occupation'], users)  

for occupation, people in sorted(grouped.items()):  
    print('-----------------------------')  
    print(occupation)  
    for person in people:  
        print(f"{person['first_name']} {person['last_name']}")  
```  

The lambda receives one user dictionary and returns the value of its  
`'occupation'` field. All users with the same occupation end up in the same  
list. There is no sorting step before grouping: `group_by` does not require it.  

Here we loop over `sorted(grouped.items())` only so the groups are printed in  
alphabetical order. Sorting changes the display order, not the grouping.  

### Grouping named tuples  

The same idea works with objects and named tuples. A `namedtuple` is a small,  
lightweight record type from the standard library: its fields have names and  
are accessed with a dot, like `user.occupation`.  

```python  
from collections import namedtuple  

from funcy import group_by  

User = namedtuple('User', 'first_name last_name occupation')  

users = [  
    User('John', 'Doe', 'gardener'),  
    User('Roger', 'Roe', 'driver'),  
    User('Adam', 'Novak', 'teacher'),  
    User('Paul', 'Novak', 'programmer'),  
    User('Roman', 'Meszaros', 'programmer'),  
    User('Tomas', 'Bruzik', 'driver'),  
]  

grouped = group_by(lambda user: user.occupation, users)  

for occupation, people in grouped.items():  
    print('-----------------------------')  
    print(occupation)  
    for person in people:  
        print(person)  
```  

Again, we did not sort `users` before grouping. `group_by` collects all drivers  
together even though they are not next to each other in the original list.  

## Bonus: caching results with memoize  

Some functions repeat the same expensive calculation again and again. The  
`@memoize` decorator remembers the result for each set of arguments and returns  
the saved result next time.  

A classic example is the Fibonacci sequence, where a naive recursive function  
recomputes the same values many times:  

```python  
from funcy import memoize  


@memoize  
def fibonacci(n):  
    if n < 2:  
        return n  
    return fibonacci(n - 1) + fibonacci(n - 2)  


print(fibonacci(10))  # 55  
print(fibonacci(30))  # 832040  
```  

The line `@memoize` above the function is a **decorator**: it wraps `fibonacci`  
in a small cache. The first time `fibonacci(30)` is called, the results for  
smaller values are stored; later calls reuse them, so the calculation finishes  
quickly.  

Memoized arguments should be hashable values such as numbers, strings, or  
tuples. The cache is available as `fibonacci.memory` if you are curious what was  
stored.  

## Quick summary  

| Function | What it does | Result type |  
|---|---|---|  
| `filter` | keep items matching a condition | iterator |  
| `lfilter` | keep items matching a condition | list |  
| `map` | transform every item with a function | iterator |  
| `lmap` | transform every item with a function | list |  
| `distinct` | remove duplicates, keep first occurrence order | iterator |  
| `flatten` | flatten nested lists/tuples | iterator |  
| `select_keys` | keep dictionary entries whose key matches | dictionary |  
| `select_values` | keep dictionary entries whose value matches | dictionary |  
| `project` | keep only selected dictionary keys | dictionary |  
| `omit` | remove selected dictionary keys | dictionary |  
| `merge` | combine dictionaries (later keys win) | dictionary |  
| `compose` | chain functions right to left: `f(g(x))` | function |  
| `rcompose` | chain functions left to right: `g(f(x))` | function |  
| `nth` | get the item at a zero-based position | item or `None` |  
| `cycle` | repeat a sequence forever | infinite iterator |  
| `repeatedly` | call a function forever | infinite iterator |  
| `take` | take the first `n` items | list |  
| `partition` | split into fixed-size groups, drop the remainder | iterator of lists |  
| `chunks` | split into groups, keep a shorter last group | iterator of lists |  
| `group_by` | group items by a key function | defaultdict of lists |  
| `memoize` | cache a function's results | function |  

## What to remember  

- Import only the functions you need: `from funcy import lmap, group_by`.  
- Some functions return lazy iterators; use `list(...)` to see all items.  
- `lmap` and `lfilter` are list-returning versions of `map` and `filter`.  
- `distinct` keeps order; `set` does not.  
- `group_by` groups all equal keys anywhere in the sequence — sorting is not  
  required.  
- Check the official documentation at <https://funcy.readthedocs.io/> for more  
  functions and details.  
