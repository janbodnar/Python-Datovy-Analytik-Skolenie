# Scatter charts  

A scatter chart draws one dot for each observation. Each dot has an x value and  
a y value. We use scatter charts to see the **relationship between two numeric  
variables**: for example, does a product with a higher price sell fewer units?  
Do taller people weigh more?  

A scatter chart can also show a third variable through marker **size** and a  
fourth through **color** (then it is often called a bubble chart).  

## Simple example  

```python  
import matplotlib.pyplot as plt  

x_axis = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
y_axis = [5, 16, 34, 56, 32, 56, 32, 12, 76, 89]  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.scatter(x_axis, y_axis, color='darkblue', marker='x', label='item 1')  

ax.set_title('Prices over 10 years')  
ax.set_xlabel('Time (years)')  
ax.set_ylabel('Price (dollars)')  
ax.grid(True)  
ax.legend()  

fig.tight_layout()  
fig.savefig('scatter_basic.png', bbox_inches='tight')  
plt.show()  
```  

Unlike `ax.plot`, `ax.scatter` draws only markers; it does not connect them with  
a line.  

## Random values  

When you generate random values, set a seed first with `np.random.seed(...)`.  
The seed makes the "random" numbers repeatable, so your chart stays the same  
every time you run the script.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

x = np.linspace(1, 40, 40)  
y = np.random.randint(-50, 50, 40)  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.scatter(x, y)  

ax.set_title('Scatter chart with random values')  
ax.set_xlabel('x')  
ax.set_ylabel('y')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('scatter_random.png', bbox_inches='tight')  
plt.show()  
```  

## Size of markers  

The `s` parameter controls the marker **area** (in points squared). Bigger  
numbers make bigger dots. Note that the parameter is named `s` (short for  
size), not `sizes`.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

x = np.linspace(1, 40, 40)  
y = np.random.randint(-50, 50, 40)  
s = np.random.randint(20, 400, 40)  # area of each marker  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.scatter(x, y, s=s, alpha=0.6, edgecolors='black')  

ax.set_title('Scatter chart with different marker sizes')  
ax.set_xlabel('x')  
ax.set_ylabel('y')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('scatter_sizes.png', bbox_inches='tight')  
plt.show()  
```  

Why use small numbers like 20 to 400? The value is an area in points squared,  
so even `s=100` is already a fairly large dot. Values like `s=10000` would  
produce huge overlapping circles.  

## Marker shapes  

Just like line markers, scatter markers can have different shapes. Here is a  
small comparison of several markers, each with its own label.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

x = np.linspace(1, 10, 10)  
markers = ['.', '+', 'p', '*', 'X']  
labels = ['point', 'plus', 'pentagon', 'star', 'x']  
offsets = [-40, -20, 0, 20, 40]  

fig, ax = plt.subplots(figsize=(8, 4))  

for marker, label, offset in zip(markers, labels, offsets):  
    y = np.random.randint(-20, 21, 10) + offset  
    ax.scatter(x, y, marker=marker, label=label, s=60)  

ax.set_title('Marker shapes')  
ax.set_xlabel('x')  
ax.set_ylabel('y')  
ax.legend(title='Marker')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('scatter_markers.png', bbox_inches='tight')  
plt.show()  
```  

Each call to `ax.scatter` adds one group of points to the same chart. The loop  
avoids repeating the same four lines five times.  

## Two datasets  

To compare two groups, draw two scatter calls and give each one a color, marker,  
and label. The legend then explains the colors.  

```python  
import matplotlib.pyplot as plt  

x_axis1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
y_axis1 = [5, 16, 34, 56, 32, 56, 32, 12, 76, 89]  

x_axis2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
y_axis2 = [53, 6, 46, 36, 15, 64, 73, 25, 82, 9]  

fig, ax = plt.subplots(figsize=(8, 4))  
ax.scatter(x_axis1, y_axis1, color='darkblue', marker='x', label='item 1')  
ax.scatter(x_axis2, y_axis2, color='darkred', marker='o', label='item 2')  

ax.set_title('Prices over 10 years')  
ax.set_xlabel('Time (years)')  
ax.set_ylabel('Price (dollars)')  
ax.grid(True)  
ax.legend()  

fig.tight_layout()  
fig.savefig('scatter_two.png', bbox_inches='tight')  
plt.show()  
```  

## Colors and transparency  

In a **bubble chart**, marker size and marker color represent additional  
variables. Passing an array of numbers to `c=` makes Matplotlib map each number  
to a color from a colormap. `plt.colorbar()` adds a scale on the side so the  
reader can decode the colors.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

x = np.random.randint(100, size=100)  
y = np.random.randint(100, size=100)  
colors = np.random.randint(100, size=100)  
sizes = 10 * np.random.randint(10, 100, size=100)  

fig, ax = plt.subplots(figsize=(8, 5))  
scatter = ax.scatter(  
    x, y,  
    c=colors,            # number -> color  
    s=sizes,             # number -> marker size  
    cmap='nipy_spectral',  # which color palette to use  
    alpha=0.5,           # transparent so overlapping dots are visible  
    edgecolors='none',  
)  

# Add the color scale on the right  
fig.colorbar(scatter, ax=ax, label='Color value')  

ax.set_title('Bubble chart')  
ax.set_xlabel('x')  
ax.set_ylabel('y')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('scatter_colors.png', bbox_inches='tight')  
plt.show()  
```  

`alpha=0.5` is especially important in dense scatter charts: without it, dots  
hide each other completely. The variable returned by `ax.scatter` (here called  
`scatter`) contains the color mapping, which is why we pass it to `colorbar`.  

## Adding labels to points  

If there are only a few points, you can write a name next to each one with  
`ax.annotate`. This makes a scatter chart much easier to read.  

```python  
import matplotlib.pyplot as plt  

products = ['Chai', 'Chang', 'Aniseed Syrup', 'Chef Anto', 'Ikura']  
unit_price = [18.0, 19.0, 10.0, 22.0, 31.0]  
units_in_stock = [39, 17, 13, 53, 31]  

fig, ax = plt.subplots(figsize=(8, 5))  
ax.scatter(unit_price, units_in_stock, s=80, color='tab:purple', alpha=0.7)  

for name, price, stock in zip(products, unit_price, units_in_stock):  
    ax.annotate(name, xy=(price, stock), xytext=(5, 5), textcoords='offset points')  

ax.set_title('Price vs units in stock')  
ax.set_xlabel('Unit price ($)')  
ax.set_ylabel('Units in stock')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('scatter_labels.png', bbox_inches='tight')  
plt.show()  
```  

`textcoords='offset points'` with `xytext=(5, 5)` places the text 5 points to  
the right and 5 points above the dot, so it does not cover the marker.  

## Quick summary  

- `ax.scatter(x, y)` draws dots; `ax.plot` would connect them with a line.  
- `s=` sets the marker size, `c=` sets the color, `marker=` sets the shape.  
- `alpha=` adds transparency so overlapping dots remain visible.  
- `c=` with numbers and `cmap=` makes a color scale; `fig.colorbar(...)` shows  
  the scale.  
- `np.random.seed(...)` makes random examples reproducible.  
- Too many labels or dots? Split the data or use a heatmap instead.  
