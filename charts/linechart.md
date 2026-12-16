# Line charts  

A line chart connects data points with straight line segments. We use it when  
the order of the points matters: usually time (years, months, days) or another  
continuous value such as temperature or distance.  

Line charts are great for showing **trends**: is a value going up, going down, or  
staying the same?  

## Straight line  

Let us start with a simple line chart: unemployment in the US over several  
years.  

```python  
import matplotlib.pyplot as plt  

# Data: years on the x axis, unemployment rate on the y axis  
year = [1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010]  
unemployment_rate = [9.8, 12, 8, 7.2, 6.9, 7, 6.5, 6.2, 5.5, 6.3]  

fig, ax = plt.subplots(figsize=(8, 4))  
ax.plot(year, unemployment_rate, marker='o')  

ax.set_title('Unemployment in the US')  
ax.set_xlabel('Year')  
ax.set_ylabel('Unemployment rate (%)')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_basic.png', bbox_inches='tight')  
plt.show()  
```  

The first list goes on the x axis (horizontal), the second list on the y axis  
(vertical). Matplotlib pairs them up: `(1920, 9.8)`, `(1930, 12)`, and so on.  

> **Tip:** Always tell the reader what the y axis means. A number like `12` could  
> be a percentage, a price, or a count.  

## Line color, style, and markers  

Matplotlib has several options for how a line looks:  

- **Line style:** `'-'` solid, `'--'` dashed, `'-.'` dash-dot, `':'` dotted.  
- **Marker:** `'o'` circle, `'s'` square, `'^'` triangle, `'x'` cross, `'*'`  
  star.  
- **Color:** a color name like `'red'`, or a hex code like `'#00abc0'`.  
- **Width:** `lw=2` (short for `linewidth=2`).  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

x = np.array([1, 2, 3, 4])  
y = 2 * x + 1  

fig, ax = plt.subplots(figsize=(6, 4))  
ax.plot(x, y, linestyle='-.', marker='o', color='#00abc0', lw=2)  

ax.set_ylim(bottom=0)  # start the y axis at zero  
ax.set_title('Line chart')  
ax.set_xlabel('x values')  
ax.set_ylabel('y values')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_styles.png', bbox_inches='tight')  
plt.show()  
```  

`ax.set_ylim(bottom=0)` is useful when your values are all positive: starting  
the y axis at zero avoids exaggerating small differences.  

## Curved line (sine wave)  

A line chart is not only for business data. Functions and smooth curves are also  
often drawn this way.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

# 300 time points from 0 to 3 seconds  
t = np.arange(0.0, 3.0, 0.01)  
s = np.sin(2.5 * np.pi * t)  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.plot(t, s)  

ax.set_title('Sine Wave')  
ax.set_xlabel('time (s)')  
ax.set_ylabel('voltage (mV)')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_sine.png', bbox_inches='tight')  
plt.show()  
```  

Here `t` is a NumPy array with many small steps. More points make the line look  
smooth.  

## Markers on a line  

Markers help you see the exact data points, especially when there are only a few  
of them.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

# Fix the random seed so the chart looks the same every time  
np.random.seed(42)  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.plot(  
    np.random.rand(20),  
    marker='o',    # circle marker  
    ms=12,         # marker size  
    lw=2,          # line width  
    alpha=0.7,     # slight transparency  
    mfc='orange',  # marker fill color  
)  
ax.grid(True)  
ax.set_title('A line with markers')  
ax.set_xlabel('Point number')  
ax.set_ylabel('Random value')  

fig.tight_layout()  
fig.savefig('line_markers.png', bbox_inches='tight')  
plt.show()  
```  

When you pass only one list to `plot`, Matplotlib uses `0, 1, 2, ...` for the x  
axis and your list for the y axis.  

## Multiple lines and legends  

To compare several series, draw more lines on the same axes and add a legend. A  
legend is a small box that tells the reader which line is which.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

# Fix the seed because np.random.randn() generates random noise  
np.random.seed(42)  

x = np.linspace(0, 30)  # 50 points by default  
fig, ax = plt.subplots(figsize=(8, 4))  

ax.plot(x, np.sin(x) + x + np.random.randn(50), label='x + noise')  
ax.plot(x, np.sin(x) + 0.5 * x + np.random.randn(50), label='0.5x + noise')  
ax.plot(x, np.sin(x) + 2 * x + np.random.randn(50), label='2x + noise')  
ax.plot(x, np.sin(x) - 0.5 * x + np.random.randn(50), label='-0.5x + noise')  
ax.plot(x, np.sin(x) - 2 * x + np.random.randn(50), label='-2x + noise')  
ax.plot(x, np.sin(x) + np.random.randn(50), label='noise only')  

ax.set_title('Multiple lines')  
ax.set_xlabel('x')  
ax.set_ylabel('y')  
ax.legend(title='Lines', loc='upper left')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_multiple.png', bbox_inches='tight')  
plt.show()  
```  

The `label` parameter is the text shown in the legend. Without a `label`,  
`ax.legend()` has nothing to show for that line.  

You can place the legend in different corners with `loc`: `'upper right'`,  
`'upper left'`, `'lower left'`, `'lower right'`, `'best'`, and others.  

### Legend with text expressions  

Matplotlib can render simple math notation with LaTeX-like syntax inside `$...$`.  
For example, `$x^{2}$` shows x squared and `$2^{x}$` shows 2 to the power x.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

x = np.linspace(-5, 5, 50)  
y1 = 2 ** x + 1  
y2 = 2 * x + 5  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.plot(x, y1, label=r'$2^{x} + 1$')  
ax.plot(x, y2, label=r'$2x + 5$')  

ax.set_title('Lines with legend')  
ax.set_xlabel('x')  
ax.set_ylabel('y')  
ax.legend(title='Functions')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_legend_math.png', bbox_inches='tight')  
plt.show()  
```  

### Legend using line objects  

Sometimes you need to store the line returned by `plot` and pass it to `legend`  
yourself. Note that `plot` returns a list of lines, so `l1, = ax.plot(...)`  
unpacks the first (and here only) line.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

t1 = np.arange(0.0, 2.0, 0.1)  
t2 = np.arange(0.0, 2.0, 0.01)  

fig, ax = plt.subplots(figsize=(7, 4))  

l1, = ax.plot(t1, np.exp(t1))  
l2, = ax.plot(t2, np.sin(2 * np.pi * t2))  

ax.legend((l1, l2), ('value 1', 'value 2'), loc='upper right', shadow=True)  
ax.set_xlabel('x values')  
ax.set_ylabel('y values')  
ax.set_title('Legends')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_legend_handles.png', bbox_inches='tight')  
plt.show()  
```  

## Predefined styles  

Instead of styling every chart by hand, you can apply a whole theme. Matplotlib  
ships with several themes, for example `'ggplot'`, `'fivethirtyeight'`, and  
`'dark_background'`.  

Call `plt.style.use(...)` **before** creating the chart.  

```python  
import numpy as np  
import matplotlib.pyplot as plt  

t = np.arange(0.0, 3.0, 0.01)  
s = np.sin(2.5 * np.pi * t)  

# Try other themes too:  
# plt.style.use('dark_background')  
# plt.style.use('ggplot')  
plt.style.use('fivethirtyeight')  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.plot(t, s)  

ax.set_xlabel('time (s)')  
ax.set_ylabel('voltage (mV)')  
ax.set_title('Sine Wave')  

fig.tight_layout()  
fig.savefig('line_style_theme.png', bbox_inches='tight')  
plt.show()  
```  

## Setting axis limits  

`set_xlim` and `set_ylim` control the visible range of an axis. This is handy  
when you want some empty space around the data or want to zoom in on a region.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

x = np.linspace(0, 10, 1000)  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.plot(x, np.sin(x))  

ax.set_xlim(-1, 11)  
ax.set_ylim(-1.5, 1.5)  
ax.set_title('Axis limits')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_limits.png', bbox_inches='tight')  
plt.show()  
```  

## Dates on the x axis  

When your x values are dates, Matplotlib can format the axis nicely. Just pass  
Python `date` objects (or Pandas timestamps) instead of strings.  

```python  
from datetime import date  
import matplotlib.pyplot as plt  

dates = [  
    date(2024, 1, 1),  
    date(2024, 2, 1),  
    date(2024, 3, 1),  
    date(2024, 4, 1),  
    date(2024, 5, 1),  
    date(2024, 6, 1),  
]  
sales = [120, 135, 150, 142, 170, 190]  

fig, ax = plt.subplots(figsize=(8, 4))  
ax.plot(dates, sales, marker='o')  

ax.set_title('Monthly sales in 2024')  
ax.set_xlabel('Date')  
ax.set_ylabel('Sales ($)')  
ax.grid(True)  

# Rotate date labels so they do not overlap  
fig.autofmt_xdate()  
fig.tight_layout()  
fig.savefig('line_dates.png', bbox_inches='tight')  
plt.show()  
```  

> **Tip:** If your dates are text like `'2024-01-01'`, convert them to real  
> dates first. With Pandas you can use  
> `pd.to_datetime(df['date'])`. Matplotlib then knows how to space them by time,  
> not as unrelated category names.  

## Filling the area between two lines  

Sometimes we want to show a range: minimum and maximum temperatures, or a  
lower and upper estimate. `fill_between` colors the space between two lines.  

```python  
import matplotlib.pyplot as plt  

days = [1, 2, 3, 4, 5, 6, 7]  
temp_min = [2, 3, 1, 4, 6, 5, 7]  
temp_max = [10, 12, 11, 14, 16, 15, 17]  

fig, ax = plt.subplots(figsize=(8, 4))  
ax.plot(days, temp_max, color='tab:red', marker='o', label='Maximum')  
ax.plot(days, temp_min, color='tab:blue', marker='o', label='Minimum')  

# Color the space between the minimum and maximum lines  
ax.fill_between(days, temp_min, temp_max, color='orange', alpha=0.2, label='Daily range')  

ax.set_title('Daily temperature range')  
ax.set_xlabel('Day')  
ax.set_ylabel('Temperature (°C)')  
ax.legend()  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_fill_between.png', bbox_inches='tight')  
plt.show()  
```  

`alpha=0.2` makes the filled area transparent, so the grid and labels stay  
visible through it.  

## Highlighting a point with an annotation  

An annotation is a text label with an optional arrow. It is a good way to point  
out the maximum value, an important event, or an outlier.  

```python  
import matplotlib.pyplot as plt  

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']  
sales = [120, 135, 150, 142, 170, 190]  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.plot(months, sales, marker='o')  

# Point out the highest value  
ax.annotate(  
    'Best month: 190',  
    xy=('Jun', 190),             # the point we point to  
    xytext=('Apr', 180),         # where the text is placed  
    arrowprops=dict(arrowstyle='->', color='gray'),  
)  

ax.set_title('Monthly sales')  
ax.set_xlabel('Month')  
ax.set_ylabel('Sales ($)')  
ax.grid(True)  

fig.tight_layout()  
fig.savefig('line_annotation.png', bbox_inches='tight')  
plt.show()  
```  

## Quick summary  

- `ax.plot(x, y)` draws a line.  
- `label=` plus `ax.legend()` explains multiple lines.  
- `marker=`, `linestyle=`, `color=`, `lw=`, and `alpha=` change the look.  
- `ax.set_xlim(...)` and `ax.set_ylim(...)` control the visible range.  
- Real `date` values give a proper time axis.  
- `ax.fill_between(...)` shows a range between two lines.  
- `ax.annotate(...)` adds a note with an arrow.  
