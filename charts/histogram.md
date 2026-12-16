# Histograms, box plots, and violin plots  

How do you show **how values are distributed**? Not just the average, but where  
most values cluster, how spread out they are, and whether there are unusual  
values far from the rest.  

Three common tools for this are:  

- **Histogram** — counts how many values fall into ranges (bins).  
- **Box plot** — summarizes a distribution with median, quartiles, and outliers.  
- **Violin plot** — combines a box plot with a smoothed shape of the distribution.  

> **Histogram or bar chart?** A bar chart compares separate categories (for  
> example, countries or products). A histogram shows a continuous number (for  
> example, age or price) divided into intervals, so its bars touch each other.  

## Basic histogram  

This example generates 10,000 random IQ scores from a normal distribution and  
shows how they are spread out.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

# Make the random numbers repeatable  
np.random.seed(42)  

mu, sigma = 100, 15  
x = mu + sigma * np.random.randn(10000)  

fig, ax = plt.subplots(figsize=(8, 4))  

# hist returns: counts, bin edges, and the bar patches  
# density=True makes the total area equal to 1, so the y axis is probability density  
n, bins, patches = ax.hist(  
    x,  
    50,                   # number of bins  
    density=True,  
    facecolor='#280098',  
    alpha=0.75,  
)  

ax.set_xlabel('IQ')  
ax.set_ylabel('Probability density')  
ax.set_title('Distribution of IQ')  

# Add a text note with the mean and standard deviation  
ax.text(60, 0.025, r'$\mu=100,\ \sigma=15$')  

ax.set_xlim(40, 160)  
ax.set_ylim(0, 0.03)  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('histogram_iq.png', bbox_inches='tight')  
plt.show()  
```  

The distribution looks like a bell curve: most people have values near the mean  
of 100, and fewer people have very low or very high values. That is what a  
normal distribution looks like.  

## Changing the number of bins  

The `bins` parameter is the most important choice for a histogram. Too few bins  
hides details; too many bins shows random noise. Let us compare three choices  
using the same data.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  
scores = np.random.normal(65, 12, 500)  

fig, axs = plt.subplots(1, 3, figsize=(12, 4), sharey=True)  

for ax, number_of_bins in zip(axs, [5, 20, 50]):  
    ax.hist(scores, bins=number_of_bins, color='tab:blue', edgecolor='white')  
    ax.set_title(f'bins={number_of_bins}')  
    ax.set_xlabel('Score')  
    ax.set_xlim(20, 110)  
    ax.grid(axis='y', alpha=0.3)  

axs[0].set_ylabel('Number of students')  
fig.suptitle('Same data, different number of bins')  
fig.tight_layout()  
fig.savefig('histogram_bins.png', bbox_inches='tight')  
plt.show()  
```  

With 5 bins you only see a rough shape. With 50 bins the bars become jagged and  
noisy. A middle value like 20 is often a good start; try a few values and pick  
the one that makes the pattern easiest to see.  

## Comparing two groups  

To compare two distributions in one chart, draw two histograms with  
transparency (`alpha`) and a legend. Use the same bin edges for both groups so  
the comparison is fair.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

class_a = np.random.normal(70, 8, 300)  
class_b = np.random.normal(77, 10, 300)  

# Common bins so both histograms use the same intervals  
bins = np.linspace(40, 110, 25)  

fig, ax = plt.subplots(figsize=(8, 4))  
ax.hist(class_a, bins=bins, alpha=0.6, label='Class A', color='tab:blue')  
ax.hist(class_b, bins=bins, alpha=0.6, label='Class B', color='tab:orange')  

ax.set_title('Exam scores in two classes')  
ax.set_xlabel('Score')  
ax.set_ylabel('Number of students')  
ax.legend()  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('histogram_two_groups.png', bbox_inches='tight')  
plt.show()  
```  

Class B is shifted a little to the right — its students scored higher on  
average. Overlap between the bars shows that the two groups still have many  
similar scores.  

## Box plots  

A box plot (also called a box-and-whisker plot) is a compact summary of a  
distribution. For each group you see:  

- the **box** from the first quartile (25%) to the third quartile (75%),  
- the **line inside the box**: the median (50%),  
- the **whiskers** extending to the rest of the data within 1.5 times the box  
  height,  
- individual points beyond the whiskers: potential **outliers**.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

scores_a = np.random.normal(70, 8, 100)  
scores_b = np.random.normal(78, 10, 100)  
scores_c = np.random.normal(66, 12, 100)  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.boxplot(  
    [scores_a, scores_b, scores_c],  
    patch_artist=True,  
    boxprops={'facecolor': 'lightblue', 'color': 'navy'},  
    medianprops={'color': 'red', 'linewidth': 2},  
)  

ax.set_xticks([1, 2, 3])  
ax.set_xticklabels(['Class A', 'Class B', 'Class C'])  
ax.set_title('Exam score distribution by class')  
ax.set_xlabel('Class')  
ax.set_ylabel('Score')  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('boxplot_scores.png', bbox_inches='tight')  
plt.show()  
```  

Class B has the highest median. Class C has a taller box, which means its  
scores are more spread out: the middle half of students differs more.  

Box plots are especially useful when you need to compare many groups in a small  
space. They hide the exact shape of the distribution, though — that is where  
violin plots help.  

## Violin plots  

A violin plot shows the same summary as a box plot, but also draws a smooth  
shape showing where values are dense. A wider part means more data points are  
near that value.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  

np.random.seed(42)  

scores_a = np.random.normal(70, 8, 100)  
scores_b = np.random.normal(78, 10, 100)  
scores_c = np.random.normal(66, 12, 100)  

fig, ax = plt.subplots(figsize=(7, 4))  
ax.violinplot(  
    [scores_a, scores_b, scores_c],  
    showmeans=True,  
    showmedians=True,  
)  

ax.set_xticks([1, 2, 3])  
ax.set_xticklabels(['Class A', 'Class B', 'Class C'])  
ax.set_title('Exam score distribution by class')  
ax.set_xlabel('Class')  
ax.set_ylabel('Score')  
ax.grid(axis='y', alpha=0.3)  

fig.tight_layout()  
fig.savefig('violin_scores.png', bbox_inches='tight')  
plt.show()  
```  

Each "violin" is wide where many students scored and narrow where few did. The  
extra markers show the median and the mean.  

## Quick summary  

- Use a histogram to see the shape of one or two distributions.  
- `bins=` controls the detail: too small hides the shape, too large adds noise.  
- `density=True` shows probability density instead of raw counts.  
- `alpha=` makes overlapping histograms visible.  
- A box plot is compact and great for comparing several groups.  
- A violin plot adds the distribution shape to the box plot summary.  
