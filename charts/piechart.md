# Pie charts  

A pie chart is a circle divided into slices. Each slice shows a **part of a  
whole** — all slices together represent 100%.  

Pie charts are easy to understand but hard to read precisely. Use them when you  
have only a few categories (for example, 3 to 6) and you want to show a simple  
share. If you need to compare many values, a bar chart is usually clearer.  

The default starting angle is 0° (on the right side), and slices are drawn  
counterclockwise.  

## Simple example  

The `startangle` option rotates the whole pie. Here we start at 90°, so the  
first slice begins at the top.  

```python  
import matplotlib.pyplot as plt  

labels = ['FreeBSD', 'NetBSD', 'Linux', 'Windows', 'Apple']  
quantity = [4, 3, 12, 6, 2]  
colors = ['yellowgreen', 'gold', 'lightskyblue', 'lightcoral', 'orange']  

fig, ax = plt.subplots(figsize=(6, 6))  
ax.pie(quantity, labels=labels, colors=colors, startangle=90)  

# Keep the pie circular, not stretched into an oval  
ax.axis('equal')  
ax.set_title('Operating systems in the lab')  

fig.tight_layout()  
fig.savefig('pie_simple.png', bbox_inches='tight')  
plt.show()  
```  

The values in `quantity` are relative: they do not need to add up to 100.  
Matplotlib calculates each slice's angle from its share of the total.  

## Showing slice values (percentages)  

The `autopct` option writes the percentage inside each slice. The format string  
works like Python's `%` formatting:  

- `'%1.1f%%'` shows one decimal place and a percent sign, for example `12.5%`.  
- `'%1.0f%%'` shows a whole number, for example `13%`.  

```python  
import matplotlib.pyplot as plt  

labels = ['FreeBSD', 'NetBSD', 'Linux', 'Windows', 'Apple']  
quantity = [4, 3, 12, 6, 2]  

fig, ax = plt.subplots(figsize=(7, 5))  
ax.pie(  
    quantity,  
    labels=labels,  
    autopct='%1.1f%%',  
    startangle=90,  
    textprops={'fontsize': 10},  
)  
ax.axis('equal')  
ax.legend(title='Operating systems', loc='upper right')  

fig.tight_layout()  
fig.savefig('pie_percent.png', bbox_inches='tight')  
plt.show()  
```  

> **Tip:** You can add `shadow=True` to any `pie` call to draw a simple drop  
> shadow. It is optional and mostly decorative.  

## Exploding a slice  

An "exploded" slice is pulled slightly out of the pie. This is often used to  
highlight one slice — here FreeBSD.  

The `explode` list has one number per slice. `0` means "stay in place", and  
`0.2` moves that slice outward by 20% of the radius.  

```python  
import matplotlib.pyplot as plt  

labels = ['FreeBSD', 'NetBSD', 'Linux', 'Windows', 'Apple']  
quantity = [4, 3, 12, 6, 2]  
explode = [0.2, 0, 0, 0, 0]  

fig, ax = plt.subplots(figsize=(6, 6))  
ax.pie(  
    quantity,  
    labels=labels,  
    explode=explode,  
    autopct='%1.1f%%',  
    startangle=90,  
)  
ax.axis('equal')  
ax.set_title('Highlighting FreeBSD')  

fig.tight_layout()  
fig.savefig('pie_exploded.png', bbox_inches='tight')  
plt.show()  
```  

## Donut chart  

A donut chart is a pie chart with a hole in the middle. You make it by setting a  
wedge width smaller than 1. The hole leaves room for a summary number or a  
title, and many people find donuts easier on the eye.  

```python  
import matplotlib.pyplot as plt  

labels = ['FreeBSD', 'NetBSD', 'Linux', 'Windows', 'Apple']  
quantity = [4, 3, 12, 6, 2]  

fig, ax = plt.subplots(figsize=(6, 6))  
ax.pie(  
    quantity,  
    labels=labels,  
    autopct='%1.1f%%',  
    startangle=90,  
    pctdistance=0.8,  
    wedgeprops={'width': 0.4, 'edgecolor': 'white'},  
)  
ax.axis('equal')  

# Add text in the middle hole  
ax.text(0, 0, f'Total: {sum(quantity)}', ha='center', va='center', fontsize=14)  
ax.set_title('Operating systems in the lab')  

fig.tight_layout()  
fig.savefig('pie_donut.png', bbox_inches='tight')  
plt.show()  
```  

How the options work:  

- `wedgeprops={'width': 0.4}` makes each slice 40% of the radius thick, which  
  creates the hole.  
- `edgecolor='white'` draws thin white borders between slices.  
- `pctdistance=0.8` moves the percentage labels a bit outward so they sit nicely  
  inside the ring.  
- `ax.text(0, 0, ...)` places text at the center of the chart (x=0, y=0).  

## Quick summary  

- `ax.pie(values, labels=...)` draws a pie chart.  
- `autopct=` shows percentages inside slices.  
- `startangle=` rotates the chart.  
- `explode=` pulls selected slices outward.  
- `ax.axis('equal')` keeps the pie round.  
- `wedgeprops={'width': 0.4}` turns a pie into a donut.  
- For many categories, prefer a bar chart.  
