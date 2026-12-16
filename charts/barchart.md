# Bar charts  

A bar chart represents values as rectangular bars. The length of each bar shows  
the value. Bar charts are ideal for **comparing categories**: countries,  
products, days of the week, and so on.  

The bars can be drawn vertically or horizontally. Horizontal bars are easier to  
read when category names are long.  

## Vertical bar chart  

This example shows the number of Olympic gold medals won by several countries  
in London.  

```python  
import matplotlib.pyplot as plt  

# A style theme gives the chart a nicer, consistent look  
plt.style.use('ggplot')  

x = [0, 1, 2, 3, 4, 5]  
y = [46, 38, 29, 22, 13, 11]  
countries = ('USA', 'China', 'UK', 'Russia', 'South Korea', 'Germany')  

fig, ax = plt.subplots(figsize=(8, 4))  
ax.bar(x, y, align='center')  

ax.set_title('Olympic Gold medals in London')  
ax.set_ylabel('Gold medals')  
ax.set_xlabel('Countries')  

# Replace the numeric x ticks (0, 1, 2, ...) with country names  
ax.set_xticks(x)  
ax.set_xticklabels(countries)  

fig.tight_layout()  
fig.savefig('bar_vertical.png', bbox_inches='tight')  
plt.show()  
```  

Why do we need `set_xticks` and `set_xticklabels`? The bars are placed at  
positions `0, 1, 2, ...`, and we tell Matplotlib to show a country name at each  
of those positions. With a list of text labels you can also pass them directly  
to `ax.bar(countries, y)`, but the numeric version makes the positions explicit.  

## Horizontal bar chart  

When labels are long, horizontal bars are often better because the text reads  
normally from left to right. The function is `barh` (bar horizontal): the first  
argument is the y position and the second is the bar length.  

```python  
import matplotlib.pyplot as plt  

plt.style.use('ggplot')  

# Positions 0..14 (one per operation type)  
y_positions = range(15)  
counts = [543, 31, 5, 5, 22, 5, 37, 31, 27, 4, 6, 15, 49, 19, 7]  

operations = (  
    'Katarakta',  
    'PPV / vitrektómia/',  
    'Serkláž',  
    'Operácia glaukómu',  
    'Blefaroplastika',  
    'Pterýgium',  
    'Chalaseon',  
    'Xantelazma',  
    'Cysta+tu papil',  
    'Entropium, Ektropium',  
    'Elektrokoagulácia',  
    'Laser sietnice',  
    'Jag laser',  
    'Iridotómia',  
    'Iné',  
)  

fig, ax = plt.subplots(figsize=(8, 6))  
ax.barh(y_positions, counts, align='center', color='tab:blue', alpha=0.5)  

ax.set_title('Eye operations in hospital Agel Košice-Šaca, 2022')  
ax.set_xlabel('Number of operations')  

ax.set_yticks(y_positions)  
ax.set_yticklabels(operations)  

# By default y=0 is at the bottom. Invert it so the first item is at the top.  
ax.invert_yaxis()  

fig.tight_layout()  
fig.savefig('bar_horizontal.png', bbox_inches='tight')  
plt.show()  
```  

`ax.invert_yaxis()` flips the y axis. Without it, the first operation would be at  
the bottom of the chart, which feels backwards for a ranked list.  

## Stacked bar chart  

A stacked bar chart puts several values on top of each other in the same bar.  
It shows both the total and the parts that make up the total.  

The key parameter is `bottom=`: it tells each new set of bars where to start.  
We keep a running total in the `bottom` array.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

# Data inspired by the Palmer penguins dataset:  
# average penguin body mass, split into "below" and "above" categories  
species = (  
    'Adelie\n' + r'$\mu=3700.66g$',  
    'Chinstrap\n' + r'$\mu=3733.09g$',  
    'Gentoo\n' + r'$\mu=5076.02g$',  
)  
weight_counts = {  
    'Below': np.array([70, 31, 58]),  
    'Above': np.array([82, 37, 66]),  
}  
width = 0.5  

fig, ax = plt.subplots(figsize=(7, 4))  
bottom = np.zeros(3)  

for label, weight_count in weight_counts.items():  
    ax.bar(species, weight_count, width, label=label, bottom=bottom)  
    bottom += weight_count  # the next stack starts at the top of this one  

ax.set_title('Penguins with above / below average body mass')  
ax.set_xlabel('Species')  
ax.set_ylabel('Number of penguins')  
ax.legend(loc='upper right')  
ax.grid(axis='y')  

fig.tight_layout()  
fig.savefig('bar_stacked.png', bbox_inches='tight')  
plt.show()  
```  

How the loop works:  

1. First iteration: `bottom` is `[0, 0, 0]`, so the "Below" bars start at zero.  
2. We add the "Below" values to `bottom`.  
3. Second iteration: the "Above" bars start exactly where the "Below" bars end.  
4. The result is one stacked bar per species.  

## Grouped bar chart  

In a grouped (side-by-side) bar chart, bars for each category stand next to each  
other instead of on top of each other. We shift each group slightly left or  
right by changing the x positions.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

categories = ['Shirts', 'Pants', 'Shoes', 'Hats']  
sales_2023 = [120, 90, 150, 60]  
sales_2024 = [140, 100, 170, 75]  

x = np.arange(len(categories))  # 0, 1, 2, 3  
width = 0.35                    # width of each bar  

fig, ax = plt.subplots(figsize=(8, 4))  

# 2023 bars are shifted left by half a bar width  
ax.bar(x - width / 2, sales_2023, width, label='2023')  
# 2024 bars are shifted right by half a bar width  
ax.bar(x + width / 2, sales_2024, width, label='2024')  

ax.set_title('Sales by category')  
ax.set_xlabel('Category')  
ax.set_ylabel('Sales')  
ax.set_xticks(x)  
ax.set_xticklabels(categories)  
ax.legend()  
ax.grid(axis='y')  

fig.tight_layout()  
fig.savefig('bar_grouped.png', bbox_inches='tight')  
plt.show()  
```  

Think of each category having its own little group of bars: the group center is  
at `x`, and the bars are moved `-width/2` and `+width/2` around it.  

## Value labels and error bars  

Numbers written on top of bars are called **value labels**. They save the reader  
from guessing values from the y axis.  

Error bars show uncertainty: for example, the standard deviation of several  
measurements.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

cities = ['Bratislava', 'Košice', 'Žilina', 'Prešov']  
average_temp = [11.5, 10.2, 9.0, 9.1]  
# A small fake uncertainty value for demonstration  
temperature_error = [0.8, 0.6, 0.7, 0.5]  

x = np.arange(len(cities))  

fig, ax = plt.subplots(figsize=(8, 4))  
bars = ax.bar(  
    x,  
    average_temp,  
    yerr=temperature_error,      # draw error bars  
    capsize=5,                   # little horizontal caps on the error bars  
    color='tab:green',  
    alpha=0.7,  
)  

# Put the bar height as text just above each bar  
ax.bar_label(bars, fmt='%.1f °C', padding=3)  

ax.set_title('Average yearly temperature')  
ax.set_xlabel('City')  
ax.set_ylabel('Temperature (°C)')  
ax.set_xticks(x)  
ax.set_xticklabels(cities)  
ax.set_ylim(0, 14)  
ax.grid(axis='y')  

fig.tight_layout()  
fig.savefig('bar_labels_errors.png', bbox_inches='tight')  
plt.show()  
```  

`ax.bar_label` is available in Matplotlib 3.4 and newer. `padding=3` moves the  
text a little away from the bar so it does not touch the edge.  

## Quick summary  

- `ax.bar(x, y)` draws vertical bars; `ax.barh(y, x)` draws horizontal bars.  
- Use `set_xticks` / `set_xticklabels` (or `set_yticks` / `set_yticklabels`) to  
  show category names.  
- `ax.invert_yaxis()` puts the first horizontal bar at the top.  
- Stacked bars use `bottom=` to start each layer where the previous one ended.  
- Grouped bars use x positions shifted by `-width/2` and `+width/2`.  
- `yerr=` adds error bars, and `ax.bar_label(...)` writes values on the bars.  
