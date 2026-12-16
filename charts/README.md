# Charts  

A chart turns numbers into a picture. Pictures are much easier to read than long  
tables of numbers: you can see a trend, compare groups, or spot an unusual value  
at a glance.  

This folder is a beginner-friendly guide to creating charts in Python. Most  
examples use **Matplotlib**, which is the standard plotting library in Python.  
We also show **Plotly** for interactive charts and **finplot** for financial  
candlestick charts.  

Every example is small, standalone, and explained step by step. You can copy one  
code block, run it, and then change it to see what happens.  

## Install  

Create a virtual environment first (recommended), then install the libraries  
used in this folder:  

```bash  
pip install matplotlib numpy pandas plotly requests  
```  

For the financial examples (`finplot.md` and the candlestick example in  
`plotly.md`):  

```bash  
pip install finplot yfinance  
```  

> **Note:** `finplot` opens a normal desktop window. On some systems it needs a  
> Qt library as well, for example `pip install PyQt5`.  

## How to run the examples  

Run the examples **from the project root** (the folder that contains `charts/`  
and `data/`). For example:  

```bash  
python my_example.py  
```  

The examples that read data use paths like `data/products.csv`, so the path  
works from the project root.  

Most Matplotlib examples finish with:  

```python  
fig.savefig('my_chart.png', bbox_inches='tight')  
plt.show()  
```  

- `fig.savefig(...)` saves the chart as a PNG image you can open later.  
- `bbox_inches='tight'` makes sure labels are not cut off at the edges.  
- `plt.show()` opens a preview window. It is optional; if you only need the  
  saved file, you can leave it out.  

## What is in this folder?  

| File | What it teaches |  
|---|---|  
| [linechart.md](linechart.md) | Line charts: trends over time, styles, legends, dates, areas, annotations |  
| [barchart.md](barchart.md) | Bar charts: vertical, horizontal, stacked, grouped, error bars |  
| [piechart.md](piechart.md) | Pie charts: parts of a whole, percentages, exploded slices, donut charts |  
| [scatterchart.md](scatterchart.md) | Scatter charts: relationships between two numbers, marker size, color |  
| [histogram.md](histogram.md) | Histograms, box plots, and violin plots: how data is distributed |  
| [heatmap.md](heatmap.md) | Heatmaps and correlation matrices |  
| [pandas_plotting.md](pandas_plotting.md) | Quick charts directly from a Pandas DataFrame |  
| [subplots.md](subplots.md) | Several charts in one figure, polar plots, twin axes, GridSpec |  
| [plotly.md](plotly.md) | Interactive charts with Plotly: line, bar, pie, treemap, scatter, histogram, box, heatmap, candlestick |  
| [finplot.md](finplot.md) | Financial candlestick charts with finplot: themes, grid, volume, moving average |  

## Your first chart  

Let us draw a simple line chart in a few small steps.  

```python  
import matplotlib.pyplot as plt  

# 1. Prepare the data: two lists of numbers  
months = [1, 2, 3, 4, 5]  
sales = [120, 150, 170, 160, 210]  

# 2. Create a figure and an axes (the drawing area)  
fig, ax = plt.subplots(figsize=(7, 4))  

# 3. Draw the line  
ax.plot(months, sales, marker='o')  

# 4. Add labels and a title so people understand the chart  
ax.set_title('Monthly sales')  
ax.set_xlabel('Month')  
ax.set_ylabel('Sales ($)')  
ax.grid(True)  

# 5. Arrange the layout, save, and show  
fig.tight_layout()  
fig.savefig('first_chart.png', bbox_inches='tight')  
plt.show()  
```  

What is happening here?  

1. `months` and `sales` are ordinary Python lists. Matplotlib accepts lists,  
   NumPy arrays, or Pandas columns.  
2. `plt.subplots()` creates two objects:  
   - `fig` (the figure) is the whole canvas or window.  
   - `ax` (the axes) is the chart inside the canvas where the data is drawn.  
3. `ax.plot(...)` draws a line through the points. `marker='o'` adds a small  
   circle at every data point.  
4. `set_title`, `set_xlabel`, and `set_ylabel` add text. `ax.grid(True)` adds  
   light grid lines, which make values easier to read.  
5. `fig.tight_layout()` adjusts spacing so labels do not overlap. Then we save  
   the image and show it.  

> **Tip:** You will see two common styles in Matplotlib: `plt.plot(...)` (short  
> and quick) and `ax.plot(...)` (the object-oriented style used here). The  
> `fig, ax` style is a bit longer, but it is clearer when a figure has several  
> charts or you need more control.  

## Which chart should I use?  

| I want to show... | Good chart | Example file |  
|---|---|---|  
| How a value changes over time | Line chart | `linechart.md` |  
| Compare values for different categories | Bar chart | `barchart.md` |  
| Parts of one whole (few categories) | Pie or donut chart | `piechart.md` |  
| Relationship between two numbers | Scatter chart | `scatterchart.md` |  
| How values are distributed | Histogram or box plot | `histogram.md` |  
| Values in a table/matrix | Heatmap | `heatmap.md` |  
| Several related charts side by side | Subplots | `subplots.md` |  

## Good habits for beginners  

- **Give each output file a unique name.** If two examples both save  
  `chart.png`, the second one silently overwrites the first.  
- **Use a fixed random seed** when you generate random numbers:  
  `np.random.seed(42)`. Then you get the same chart every time you run the code.  
- **Always add a title and axis labels.** A chart without labels is hard to  
  understand a week later.  
- **Keep one idea per chart.** If a chart needs five colors and three legends,  
  it is usually better to split it into subplots.  
- **Make small changes.** Run the example first, then change one value (a color,  
  a title, a number) and run it again. That is the fastest way to learn.  
- **Do not use a pie chart for many slices.** A bar chart is usually easier to  
  read when there are more than 5 or 6 categories.  
- **Do not trust a chart blindly.** Check that axis limits, units, and labels  
  say what the numbers really mean.  
