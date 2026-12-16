# Subplots  

Sometimes one chart is not enough. You may want to show a sine and a cosine  
wave next to each other, or compare the same data in a bar chart, a scatter  
chart, and a line chart.  

A **subplot** is a smaller chart placed inside a larger figure. Matplotlib gives  
you two ways to create them:  

- `subplot(rows, cols, index)` — create and select one subplot at a time.  
- `subplots(rows, cols)` — create a figure and all axes in one call. This is  
  usually more convenient.  

## Basic 2 × 1 subplots with `subplot`  

The call `plt.subplot(2, 1, 1)` means: a grid with **2 rows** and **1 column**,  
select subplot number **1**. Numbering starts at 1 and goes left to right, then  
top to bottom.  

```python  
import numpy as np  
import matplotlib.pyplot as plt  

x = np.arange(0, 12 * np.pi, 0.1)  
f_sin = np.sin(x)  
f_cos = np.cos(x)  

fig = plt.figure(figsize=(8, 6))  

# First subplot: 2 rows, 1 column, position 1 (top)  
plt.subplot(2, 1, 1)  
plt.plot(x, f_sin)  
plt.title('Sine')  

# Second subplot: 2 rows, 1 column, position 2 (bottom)  
plt.subplot(2, 1, 2)  
plt.plot(x, f_cos)  
plt.title('Cosine')  

fig.tight_layout()  
fig.savefig('subplots_basic.png', bbox_inches='tight')  
plt.show()  
```  

The two charts share the same x axis here, so vertical alignment helps compare  
them.  

## Creating a figure and axes with `subplots`  

`plt.subplots(1, 2)` creates one row with two columns and returns a figure and  
a grid of axes. For a single row, we can unpack the axes into `ax1, ax2`.  

```python  
import numpy as np  
import matplotlib.pyplot as plt  

x = np.linspace(0, 2 * np.pi, 200)  
y_sin = np.sin(x)  
y_cos = np.cos(x)  

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))  

ax1.plot(x, y_sin, color='tab:blue')  
ax1.set_title('Sine')  
ax1.set_xlabel('x')  
ax1.set_ylabel('value')  
ax1.grid(True, alpha=0.3)  

ax2.plot(x, y_cos, color='tab:orange')  
ax2.set_title('Cosine')  
ax2.set_xlabel('x')  
ax2.grid(True, alpha=0.3)  

fig.suptitle('Sine and cosine')  
fig.tight_layout()  
fig.savefig('subplots_side_by_side.png', bbox_inches='tight')  
plt.show()  
```  

Notice that we call methods on each axes separately (`ax1.plot`, `ax2.plot`, and  
so on). The `fig.suptitle(...)` adds one title above all subplots.  

## Creating each subplot separately: 2 × 3 grid  

Here is the same `plt.subplot` idea on a larger grid. Instead of writing the  
same six blocks by hand, a `for` loop creates all six plots. We save six small  
datasets in a list and call `plt.subplot(2, 3, i)` for each one.  

```python  
import matplotlib.pyplot as plt  

datasets = [  
    [6, 8, 2, 11],  
    [15, 25, 35, 45],  
    [2, 9, 11, 11],  
    [11, 22, 33, 55],  
    [13, 18, 11, 10],  
    [10, 20, 30, 40],  
]  

x = [0, 1, 2, 3]  

fig = plt.figure(figsize=(10, 6))  

for number, y in enumerate(datasets, start=1):  
    plt.subplot(2, 3, number)  # 2 rows, 3 columns, current position  
    plt.plot(x, y)  
    plt.title(f'Plot {number}')  

fig.suptitle('Six subplots in one figure')  
fig.tight_layout()  
fig.savefig('subplots_grid.png', bbox_inches='tight')  
plt.show()  
```  

`enumerate(datasets, start=1)` gives numbers 1..6, which match the subplot  
numbering exactly.  

## Polar projection  

A **projection** is the way data coordinates are mapped onto the drawing area.  
Most charts use rectangular (Cartesian) coordinates. A **polar projection** uses  
a radius and an angle instead of x and y.  

Polar charts are natural for:  

- **cyclical data** — hours in a day, days in a week, months in a year,  
- **directional data** — wind direction and speed,  
- **radiation patterns** — microphones, speakers, antennas,  
- anything with radial symmetry.  

Matplotlib expects angles in **radians** on a polar plot, so we convert degrees  
with `np.deg2rad`.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

# Wind directions in degrees and the wind speed in each direction  
directions = np.array([0, 45, 90, 135, 180, 225, 270, 315])  
speeds = np.array([5, 10, 15, 20, 25, 20, 15, 10])  

directions_rad = np.deg2rad(directions)  

fig = plt.figure(figsize=(6, 6))  
ax = fig.add_subplot(111, polar=True)  
ax.plot(directions_rad, speeds, 'o-', linewidth=2)  

# Put 0° at the top (North) and go clockwise like a compass  
ax.set_theta_zero_location('N')  
ax.set_theta_direction(-1)  

ax.set_title('Wind speed vs direction')  
ax.set_ylabel('Wind speed (km/h)')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('polar_wind.png', bbox_inches='tight')  
plt.show()  
```  

`fig.add_subplot(111, polar=True)` is another way to say "one row, one column,  
first position", with the extra option `polar=True`.  

## Polar subplots  

`plt.subplots` accepts `subplot_kw` — extra keyword arguments passed to every  
subplot. With `subplot_kw=dict(projection='polar')`, all subplots become polar  
plots.  

Call `fig.tight_layout()` **after** drawing the plots. If you call it before  
plotting, Matplotlib lays out empty axes and the final result can look cramped.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

x = np.linspace(0, 2 * np.pi, 200)  
y = np.sin(x ** 2)  

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4), subplot_kw=dict(projection='polar'))  

ax1.plot(x, y)  
ax1.set_title('sin(x²)')  

ax2.plot(x, y ** 2)  
ax2.set_title('sin(x²) squared')  

# tight_layout goes AFTER the plots are drawn  
fig.tight_layout()  
fig.savefig('subplots_polar.png', bbox_inches='tight')  
plt.show()  
```  

## Sharing the x axis  

With `sharex=True`, all subplots use the same x range, and only the bottom  
subplot shows x tick labels. This saves space and makes vertical comparison  
easy.  

```python  
import matplotlib.pyplot as plt  

data = {'FreeBSD': 4, 'NetBSD': 1, 'Linux': 12, 'Windows': 6, 'Apple': 2}  
keys = list(data.keys())  
vals = list(data.values())  

fig, axs = plt.subplots(3, 1, figsize=(5, 9), sharex=True)  

axs[0].bar(keys, vals)  
axs[0].set_title('Bar chart')  
axs[0].set_ylabel('Count')  

axs[1].scatter(keys, vals)  
axs[1].set_title('Scatter chart')  
axs[1].set_ylabel('Count')  

axs[2].plot(keys, vals, marker='o')  
axs[2].set_title('Line chart')  
axs[2].set_ylabel('Count')  

fig.suptitle('Operating systems in the lab')  
fig.tight_layout()  
fig.savefig('subplots_sharex.png', bbox_inches='tight')  
plt.show()  
```  

The `keys` are text categories. Matplotlib can use text labels on a line or  
scatter plot too, not only on bars, and it places them at positions 0, 1, 2, ...  

## Sharing the y axis  

`sharey=True` works the same way for the y axis: all subplots use the same  
y scale, and only the leftmost subplot shows y tick labels. That is perfect when  
you want to compare heights fairly across side-by-side charts.  

```python  
import matplotlib.pyplot as plt  

data = {'FreeBSD': 4, 'NetBSD': 1, 'Linux': 12, 'Windows': 6, 'Apple': 2}  
keys = list(data.keys())  
vals = list(data.values())  

fig, axs = plt.subplots(1, 3, figsize=(10, 3), sharey=True)  

axs[0].bar(keys, vals)  
axs[0].set_title('Bar')  

axs[1].scatter(keys, vals)  
axs[1].set_title('Scatter')  

axs[2].plot(keys, vals, marker='o')  
axs[2].set_title('Line')  

# Reduce the tick label size so long names do not overlap  
for ax in axs:  
    ax.tick_params(axis='x', labelsize=8, rotation=30)  

fig.suptitle('Operating systems in the lab')  
fig.tight_layout()  
fig.savefig('subplots_sharey.png', bbox_inches='tight')  
plt.show()  
```  

## Subplots with labels and titles (3 × 3)  

`plt.subplots(3, 3)` returns a 2D NumPy array of axes. We can:  

- loop over all axes with `axs.flat`,  
- set the x label on the whole last row with `axs[-1, :]`,  
- set the y label on the whole first column with `axs[:, 0]`,  
- use `plt.setp(...)` to set a property on many objects at once.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

fig, axs = plt.subplots(  
    3, 3,  
    figsize=(12, 8),  
    sharex=True,  
    sharey=True,  
    constrained_layout=True,  
)  

for i, ax in enumerate(axs.flat):  
    x, y = np.random.normal(size=(2, 200))  
    ax.scatter(x, y, s=8, alpha=0.6)  
    ax.set_title(f'Title {i + 1}')  

# Last row gets the x axis label, first column gets the y axis label  
plt.setp(axs[-1, :], xlabel='x axis label')  
plt.setp(axs[:, 0], ylabel='y axis label')  

fig.suptitle('Nine scatter subplots')  
fig.savefig('subplots_titles.png', bbox_inches='tight')  
plt.show()  
```  

We used `constrained_layout=True` instead of `fig.tight_layout()`. Both prevent  
overlapping labels; `constrained_layout` is designed to work well with  
`fig.suptitle()` and colorbars. Do not call both at the same time.  

## Accessing subplots with row and column numbers  

For a 2D grid you can also address individual axes with `axs[row, col]`.  
Indexing starts at 0 in Python, so the top-left chart is `axs[0, 0]`.  

```python  
import matplotlib.pyplot as plt  

fig, axs = plt.subplots(2, 2, figsize=(9, 7))  

axs[0, 0].bar(['A', 'B', 'C'], [3, 7, 5])  
axs[0, 0].set_title('Bar chart')  

axs[0, 1].scatter([1, 2, 3, 4], [2, 5, 3, 6])  
axs[0, 1].set_title('Scatter chart')  

axs[1, 0].plot([1, 2, 3, 4], [1, 4, 9, 16], marker='o')  
axs[1, 0].set_title('Line chart')  

axs[1, 1].hist([1, 2, 2, 3, 3, 3, 4, 4, 5], bins=5, edgecolor='white')  
axs[1, 1].set_title('Histogram')  

fig.suptitle('Four different chart types')  
fig.tight_layout()  
fig.savefig('subplots_2x2.png', bbox_inches='tight')  
plt.show()  
```  

## GridSpec: subplots of different sizes  

Sometimes one chart should be wider or taller than the others. `GridSpec`  
divides the figure into a grid where cells can span multiple rows or columns.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']  
sales = [120, 135, 150, 142, 170, 190]  
costs = [80, 85, 90, 88, 95, 100]  
profit = [s - c for s, c in zip(sales, costs)]  

fig = plt.figure(figsize=(9, 6))  

# 2 rows, 2 columns; top row is shorter than the bottom row  
grid = fig.add_gridspec(2, 2, height_ratios=[1, 2])  

# Top chart spans both columns  
ax_top = fig.add_subplot(grid[0, :])  
ax_top.bar(months, sales, color='tab:blue')  
ax_top.set_title('Sales')  
ax_top.set_ylabel('Sales ($)')  

# Bottom-left chart  
ax_left = fig.add_subplot(grid[1, 0])  
ax_left.plot(months, profit, marker='o', color='tab:green')  
ax_left.set_title('Profit')  
ax_left.set_ylabel('Profit ($)')  
ax_left.grid(True, alpha=0.3)  

# Bottom-right chart  
ax_right = fig.add_subplot(grid[1, 1])  
ax_right.plot(months, costs, marker='o', color='tab:red')  
ax_right.set_title('Costs')  
ax_right.set_ylabel('Costs ($)')  
ax_right.grid(True, alpha=0.3)  

fig.suptitle('Sales, profit, and costs')  
fig.tight_layout()  
fig.savefig('subplots_gridspec.png', bbox_inches='tight')  
plt.show()  
```  

`grid[0, :]` means row 0, all columns. `grid[1, 0]` and `grid[1, 1]` are the  
two bottom cells. `height_ratios=[1, 2]` makes the bottom row twice as tall as  
the top row.  

## Two y axes with `twinx`  

Sometimes two measurements have very different units — for example temperature  
in °C and rainfall in mm. Plotting them on one y axis would make one line look  
flat. `ax1.twinx()` creates a second y axis on the right side that shares the  
same x axis.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']  
temperature = [0, 2, 7, 12, 17, 21]  
rainfall = [35, 28, 40, 45, 60, 70]  

x = np.arange(len(months))  

fig, ax1 = plt.subplots(figsize=(8, 4))  

# Left y axis: temperature as a line  
ax1.plot(x, temperature, color='tab:red', marker='o', label='Temperature')  
ax1.set_xlabel('Month')  
ax1.set_ylabel('Temperature (°C)', color='tab:red')  
ax1.tick_params(axis='y', labelcolor='tab:red')  

# Right y axis: rainfall as bars  
ax2 = ax1.twinx()  
ax2.bar(x, rainfall, color='tab:blue', alpha=0.3, label='Rainfall')  
ax2.set_ylabel('Rainfall (mm)', color='tab:blue')  
ax2.tick_params(axis='y', labelcolor='tab:blue')  

ax1.set_xticks(x)  
ax1.set_xticklabels(months)  
ax1.set_title('Monthly temperature and rainfall')  

# Combine legends from both axes into one legend  
lines1, labels1 = ax1.get_legend_handles_labels()  
lines2, labels2 = ax2.get_legend_handles_labels()  
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')  

fig.tight_layout()  
fig.savefig('subplots_twinx.png', bbox_inches='tight')  
plt.show()  
```  

The two y axes are independent, so always color the axis labels to match the  
data. Otherwise the reader cannot tell which series belongs to which axis.  

## Quick summary  

- `plt.subplots(rows, cols)` is the easiest way to create multiple charts.  
- `fig, ax = plt.subplots()` for one chart; `fig, axs = plt.subplots(2, 2)` for  
  a grid (`axs[0, 1]` or `axs.flat`).  
- `sharex=True` / `sharey=True` align axes and hide repeated tick labels.  
- `subplot_kw=dict(projection='polar')` creates polar subplots.  
- `plt.setp(...)` applies the same setting to many axes at once.  
- `constrained_layout=True` or `fig.tight_layout()` prevents overlapping labels.  
- `GridSpec` allows subplots of different sizes that span rows or columns.  
- `ax.twinx()` adds a second y axis on the right.  
