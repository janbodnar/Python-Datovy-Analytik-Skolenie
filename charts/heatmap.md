# Heatmaps  

A heatmap shows numbers as colors in a grid. Each cell has a color, and the  
color scale explains which values are low and which are high.  

Heatmaps are useful for:  

- comparing many categories across two dimensions (for example, months vs  
  products),  
- showing a **correlation matrix** between numeric columns,  
- spotting patterns in tables faster than reading the numbers.  

## Basic heatmap  

The simplest way to draw a heatmap in Matplotlib is `ax.imshow`. It displays a  
2D array of numbers as an image.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

# Rows: days, columns: shifts (morning, afternoon, evening, night)  
# Values: number of tasks completed  
tasks = np.array([  
    [5, 4, 3, 2],  
    [6, 5, 4, 1],  
    [4, 6, 5, 2],  
    [7, 5, 4, 3],  
    [3, 4, 6, 4],  
])  
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']  
shifts = ['Morning', 'Afternoon', 'Evening', 'Night']  

fig, ax = plt.subplots(figsize=(7, 4))  

# 'YlOrRd' goes from light yellow (low) to dark red (high)  
image = ax.imshow(tasks, cmap='YlOrRd')  

# Add a color scale on the right  
fig.colorbar(image, ax=ax, label='Tasks completed')  

# Put a number inside every cell  
for row in range(tasks.shape[0]):  
    for col in range(tasks.shape[1]):  
        ax.text(col, row, tasks[row, col], ha='center', va='center', color='black')  

# Show names on the axes  
ax.set_xticks(range(len(shifts)))  
ax.set_xticklabels(shifts)  
ax.set_yticks(range(len(days)))  
ax.set_yticklabels(days)  

ax.set_title('Tasks completed by day and shift')  

fig.tight_layout()  
fig.savefig('heatmap_basic.png', bbox_inches='tight')  
plt.show()  
```  

How to read the indexing: `tasks[row, col]` means row first, column second.  
In the `ax.text(col, row, ...)` call, the x coordinate is the column and the y  
coordinate is the row. That is why the order is `(col, row)` there.  

## Correlation matrix heatmap  

A correlation coefficient measures how strongly two numeric variables move  
together:  

- `1.00` — perfect positive relationship (both go up together),  
- `0.00` — no linear relationship,  
- `-1.00` — perfect negative relationship (one goes up, the other goes down).  

Pandas calculates correlations for us with `df.corr()`. Plotting the result as a  
heatmap makes it easy to spot which columns are related.  

This example reads `data/products.csv`. Run it from the project root so the path  
works.  

```python  
import matplotlib.pyplot as plt  
import pandas as pd  

# Load the data  
df = pd.read_csv('data/products.csv')  

# Choose numeric columns and calculate the correlation matrix  
numeric_columns = ['id', 'unit_price', 'units_in_stock']  
correlations = df[numeric_columns].corr()  
print(correlations)  

fig, ax = plt.subplots(figsize=(6, 5))  

# vmin and vmax fix the color scale from -1 to 1, which is natural for correlation  
image = ax.imshow(correlations, cmap='coolwarm', vmin=-1, vmax=1)  
fig.colorbar(image, ax=ax, label='Correlation coefficient')  

# Put the correlation value in each cell  
for row in range(len(correlations)):  
    for col in range(len(correlations.columns)):  
        value = correlations.iloc[row, col]  
        ax.text(col, row, f'{value:.2f}', ha='center', va='center', color='black')  

ax.set_xticks(range(len(correlations.columns)))  
ax.set_xticklabels(correlations.columns, rotation=45, ha='right')  
ax.set_yticks(range(len(correlations.index)))  
ax.set_yticklabels(correlations.index)  

ax.set_title('Correlation between product columns')  

fig.tight_layout()  
fig.savefig('heatmap_correlation.png', bbox_inches='tight')  
plt.show()  
```  

Notes:  

- The diagonal is always `1.00` because every column is perfectly correlated  
  with itself.  
- The matrix is symmetric: the row `unit_price` / column `units_in_stock` cell  
  has the same value as the opposite cell.  
- Fixing `vmin=-1` and `vmax=1` matters. Without it, Matplotlib would stretch  
  colors around the data range, and zero would not look "neutral".  
- `correlations.iloc[row, col]` reads a value by numeric position. `.iloc` is  
  handy when you loop over positions instead of names.  

> **Tip:** If you use many columns, you may want to filter to interesting  
> numeric columns first. Correlation only measures **linear** relationships and  
> only works on numbers, so text columns must be left out.  

## Quick summary  

- `ax.imshow(matrix, cmap=...)` draws a 2D array as a heatmap.  
- `fig.colorbar(image, ax=ax)` explains the colors.  
- A loop with `ax.text(...)` writes values into the cells.  
- `df.corr()` computes a correlation matrix in one line.  
- Use `vmin=-1, vmax=1` for correlation heatmaps so the colors are comparable.  
