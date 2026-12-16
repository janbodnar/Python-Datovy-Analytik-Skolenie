# Statistics  

The `statistics` module is part of the Python standard library, so it needs no  
installation. It covers the basic descriptive statistics: averages, spread,  
correlation, the normal distribution and simple linear regression.  

  
## Arithmetic mean  

The mean is the sum of all values divided by their count.  

```python  
import statistics  

scores = [89, 93, 94, 99, 83, 81, 90, 78, 87, 98, 93, 92]  

mean = statistics.mean(scores)  
print(mean)  
```  

```  
$ python mean.py  
89.75  
```  

`statistics.fmean` does the same, but it always returns a float and is faster on  
large data.  

  
## Weighted mean  

In a weighted mean, some values count more than others. Here, math is half of  
the final grade, while biology and chemistry count only 10% each. The weights  
add up to 1.  

```python  
import statistics  

students = [  
    {'name': 'Paul', 'scores': {'math': 98, 'biology': 65, 'english': 89, 'chemistry': 71}},  
    {'name': 'John', 'scores': {'math': 88, 'biology': 81, 'english': 88, 'chemistry': 99}},  
    {'name': 'Boris', 'scores': {'math': 90, 'biology': 93, 'english': 70, 'chemistry': 100}},  
]  

weights = {'math': 0.5, 'biology': 0.1, 'english': 0.3, 'chemistry': 0.1}  

for student in students:  
    scores = [student['scores'][subject] for subject in weights]  
    total = statistics.fmean(scores, weights=list(weights.values()))  
    plain = statistics.fmean(scores)  
    print(f"{student['name']}: weighted {total:.1f}, plain {plain:.1f}")  
```  

```  
$ python weighted.py  
Paul: weighted 89.3, plain 80.8  
John: weighted 88.4, plain 89.0  
Boris: weighted 85.3, plain 88.2  
```  

With the plain mean, John is the best student. With the weighted mean, it is  
Paul, because he is strongest in math.  

  
## Harmonic mean  

The harmonic mean is the right average for *rates*, such as speed (km per  
hour) or price per item, when the amounts behind them are equal.  

You drive to a town at 60 km/h and back at 40 km/h. What was your average  
speed? The obvious answer, 50 km/h, is wrong. The way back is slower, so you  
spend more time driving at 40 km/h than at 60 km/h.  

```python  
import statistics  

speeds = [60, 40]  # km/h, there and back  

print('arithmetic mean:', statistics.mean(speeds))  
print('harmonic mean:', statistics.harmonic_mean(speeds))  
```  

```  
$ python harmonic.py  
arithmetic mean: 50  
harmonic mean: 48.0  
```  

We can check it: for a 120 km trip each way, the way there takes 2 hours and  
the way back 3 hours. That is 240 km in 5 hours, or 48 km/h.  

If the distances differ, pass them as `weights`. Here we drive 100 km on the  
highway and 20 km in the city:  

```python  
import statistics  

speeds = [100, 40]     # km/h on the highway and in the city  
distances = [100, 20]  # km driven at each speed  

avg = statistics.harmonic_mean(speeds, weights=distances)  
print(f'average speed: {avg:.1f} km/h')  

total_time = sum(d / s for d, s in zip(distances, speeds))  
print(f'check: {sum(distances) / total_time:.1f} km/h')  
```  

```  
$ python harmonic_w.py  
average speed: 80.0 km/h  
check: 80.0 km/h  
```  

  
## Geometric mean  

The geometric mean is the right average for values that *multiply*, such as  
yearly growth, interest rates or inflation.  

A company's revenue grows by 10%, then falls by 5%, then grows by 20%. What  
was the average yearly growth? Growing by 10% means multiplying by 1.10, so we  
first turn the percentages into growth factors.  

```python  
import statistics  

growth = [0.10, -0.05, 0.20]  # yearly change: +10%, -5%, +20%  
factors = [1 + g for g in growth]  

wrong = statistics.mean(growth)  
right = statistics.geometric_mean(factors) - 1  

print(f'arithmetic mean: {wrong:.2%}')  
print(f'geometric mean:  {right:.2%}')  

revenue = 1000  
for f in factors:  
    revenue *= f  
print(f'actual result after 3 years: {revenue:.2f}')  
print(f'with arithmetic mean:        {1000 * (1 + wrong) ** 3:.2f}')  
print(f'with geometric mean:         {1000 * (1 + right) ** 3:.2f}')  
```  

```  
$ python geometric.py  
arithmetic mean: 8.33%  
geometric mean:  7.84%  
actual result after 3 years: 1254.00  
with arithmetic mean:        1271.41  
with geometric mean:         1254.00  
```  

Only the geometric mean gives back the real result. The arithmetic mean  
overstates the growth, so be careful when you see an "average return" quoted  
somewhere.  

  
## Spread: range, variance and standard deviation  

The mean alone does not tell us how scattered the values are. Two classes can  
have the same average while one has all students around 90 and the other has  
students from 50 to 100.  

- *Range* is the difference between the largest and smallest value.  
- *Variance* is the average squared distance from the mean. The distances are  
  squared so that values below the mean (negative distance) and above it  
  (positive distance) do not cancel each other out.  
- *Standard deviation* is the square root of the variance. Squaring changed  
  the units (points became points²), and the square root brings them back, so  
  the standard deviation is easier to interpret. Roughly, it says how far a  
  typical value lies from the mean.  

```python  
import statistics  

scores = [89, 93, 94, 99, 83, 81, 90, 78, 87, 98, 93, 92]  

print('range:', max(scores) - min(scores))  
print('variance:', round(statistics.variance(scores), 2))  
print('stdev:', round(statistics.stdev(scores), 2))  
print('pstdev:', round(statistics.pstdev(scores), 2))  
```  

```  
$ python spread.py  
range: 21  
variance: 42.39  
stdev: 6.51  
pstdev: 6.23  
```  

`stdev` and `variance` assume the data is a *sample* from a larger group, for  
example 12 students out of the whole school. `pstdev` and `pvariance` are for  
data that is the *whole population*, for example every student in one class.  
When in doubt, use `stdev`.  

  
## Median  

The median is the middle value of the sorted data. If the count is even, it is  
the mean of the two middle values.  

```python  
import statistics  

salaries = [980, 770, 890, 1120, 1000, 990, 1200, 1320, 1110, 980, 5600, 7800]  

print(sorted(salaries))  
print('mean:', round(statistics.mean(salaries), 2))  
print('median:', statistics.median(salaries))  
print('median_low:', statistics.median_low(salaries))  
print('median_high:', statistics.median_high(salaries))  
```  

```  
$ python median.py  
[770, 890, 980, 980, 990, 1000, 1110, 1120, 1200, 1320, 5600, 7800]  
mean: 1980  
median: 1055.0  
median_low: 1000  
median_high: 1110  
```  

Two very high salaries pull the mean up to 1980, even though ten of the twelve  
people earn less than 1400. The median, 1055, describes a typical salary much  
better. This is why salaries and house prices are usually reported as medians.  

`median_low` and `median_high` return one of the actual values instead of  
averaging the two middle ones.  

  
## Quartiles and outliers  

`quantiles` divides sorted data into equal parts. With `n=4`, it returns the  
three *quartiles*, which split the data into four quarters: 25% of values lie  
below Q1, 50% below Q2 (the median) and 75% below Q3.  

The *interquartile range* (IQR) is the distance between Q1 and Q3:  
`IQR = Q3 − Q1`. It is the range of the middle half of the data. Unlike the  
ordinary range (max − min), it ignores the lowest and highest quarter, so a few  
extreme values cannot distort it.  

An *outlier* is a value that lies unusually far from the rest of the data. It  
may be a typing error, or a real but exceptional case, such as a director's  
salary among workers' salaries. A common rule marks a value as an outlier if it  
lies more than 1.5 × IQR below Q1 or above Q3. The factor 1.5 is a convention,  
not a law of nature.  

```python  
import statistics  

salaries = [980, 770, 890, 1120, 1000, 990, 1200, 1320, 1110, 980, 5600, 7800]  

q1, q2, q3 = statistics.quantiles(salaries, n=4)  
print(q1, q2, q3)  

iqr = q3 - q1  
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr  
outliers = [s for s in salaries if s < low or s > high]  
print('outliers:', outliers)  
```  

```  
$ python quantiles.py  
980.0 1055.0 1290.0  
outliers: [5600, 7800]  
```  

The IQR is 310, so anything above 1290 + 1.5 × 310 = 1755 counts as an  
outlier.  

  
## Mode  

The mode is the most common value. Unlike the mean and median, it also works  
with non-numeric data such as letter grades.  

```python  
import statistics  

grades = [1, 2, 1, 1, 3, 4, 4, 5, 1, 2, 3, 1, 1, 2, 3]  
print(statistics.mode(grades))  

letters = ['A', 'B', 'B', 'C', 'C', 'B', 'F', 'FX', 'C', 'D']  
print(statistics.mode(letters))  
print(statistics.multimode(letters))  
```  

```  
$ python mode.py  
1  
B  
['B', 'C']  
```  

In `letters`, both B and C appear three times. `mode` returns only the first  
one it finds, while `multimode` returns all of them.  

  
## Normal distribution  

Many measurements, such as people's heights or exam results, follow a similar  
pattern: most values lie close to the average, and the further a value is from  
the average, the rarer it is. Drawn as a chart, this gives the bell-shaped  
*normal distribution*.  

A normal distribution is fully described by two numbers: the mean (`mu`, μ)  
and the standard deviation (`sigma`, σ). A useful rule of thumb:  

| Range | Share of values |  
|-------|-----------------|  
| mean ± 1 stdev | about 68% |  
| mean ± 2 stdev | about 95% |  
| mean ± 3 stdev | about 99.7% |  

The `NormalDist` class lets us ask questions about such data.  

### What share lies below a value: cdf  

`cdf(x)` (cumulative distribution function) returns the share of values that  
are smaller than `x`. Assume adult men's heights are normally distributed with  
a mean of 180 cm and a standard deviation of 7 cm.  

```python  
from statistics import NormalDist  

heights = NormalDist(mu=180, sigma=7)  # adult men, cm  

print(f'shorter than 170 cm: {heights.cdf(170):.1%}')  
print(f'taller than 190 cm:  {1 - heights.cdf(190):.1%}')  
print(f'between 175 and 185: {heights.cdf(185) - heights.cdf(175):.1%}')  
```  

```  
$ python cdf.py  
shorter than 170 cm: 7.7%  
taller than 190 cm:  7.7%  
between 175 and 185: 52.5%  
```  

To get the share *above* a value, subtract from 1. To get the share *between*  
two values, subtract the two `cdf` results. The first two answers are equal  
because the bell curve is symmetric: 170 and 190 are both 10 cm from the mean.  

### Which value gives a share: inv_cdf  

`inv_cdf(p)` works the other way round: it returns the value below which a  
given share `p` of the data lies. Exam results have a mean of 65 and a  
standard deviation of 12. How many points does a student need to be in the top  
10%?  

```python  
from statistics import NormalDist  

scores = NormalDist(mu=65, sigma=12)  # exam results  

print(f'top 10% need at least:  {scores.inv_cdf(0.90):.1f}')  
print(f'bottom 20% are below:   {scores.inv_cdf(0.20):.1f}')  
```  

```  
$ python invcdf.py  
top 10% need at least:  80.4  
bottom 20% are below:   54.9  
```  

Being in the top 10% means being above 90% of the others, so we ask for  
`inv_cdf(0.90)`.  

### Comparing results: zscore  

A *z-score* says how many standard deviations a value lies from the mean.  
A z-score of 0 is exactly average, +1 is one standard deviation above, −2 is  
two below. It lets us compare results from different scales.  

A student got 80 points in math and 70 in English. Which result is better?  
That depends on how the rest of the class did. `NormalDist.from_samples`  
computes the mean and standard deviation from our own data.  

```python  
from statistics import NormalDist  

math_scores = [55, 62, 70, 85, 68, 74, 59, 80, 66, 81]  
english_scores = [58, 61, 63, 55, 60, 66, 57, 62, 59, 64]  

math = NormalDist.from_samples(math_scores)  
english = NormalDist.from_samples(english_scores)  

print(f'math:    mean {math.mean:.1f}, stdev {math.stdev:.1f}')  
print(f'english: mean {english.mean:.1f}, stdev {english.stdev:.1f}')  

print(f'z-score for 80 in math:    {math.zscore(80):.2f}')  
print(f'z-score for 70 in english: {english.zscore(70):.2f}')  
```  

```  
$ python zscore.py  
math:    mean 70.0, stdev 10.0  
english: mean 60.5, stdev 3.4  
z-score for 80 in math:    1.00  
z-score for 70 in english: 2.82  
```  

The math score is higher, but the English result is far more exceptional.  
Math results in the class vary a lot, so 80 is only one standard deviation  
above average. In English almost everyone scored around 60, so 70 stands out  
by nearly three standard deviations.  

  
## Correlation  

Correlation measures how strongly two variables change together. It is  
expressed by the *correlation coefficient* `r`, which ranges from −1 to +1:  

| r | Meaning |  
|---|---------|  
| close to +1 | strong positive relationship: when one grows, the other grows |  
| close to 0 | little or no linear relationship |  
| close to −1 | strong negative relationship: when one grows, the other falls |  

Correlation does not prove cause and effect. Ice cream sales and drownings are  
correlated, but both are caused by hot weather.  

The `correlation` function computes two kinds of coefficient:  

- *Pearson* (the default) measures how close the points are to a straight line.  
- *Spearman* (`method='ranked'`) only checks whether both values rise in the  
  same order, even if not along a straight line. It replaces each value with  
  its *rank* (1 for the smallest, 2 for the next, and so on) and correlates the  
  ranks.  

```python  
import statistics  

orbital_period = [88, 225, 365, 687, 4331, 10_756, 30_687, 60_190]  # days  
dist_from_sun = [58, 108, 150, 228, 778, 1_400, 2_900, 4_500]  # million km  

pearson = statistics.correlation(orbital_period, dist_from_sun)  
spearman = statistics.correlation(orbital_period, dist_from_sun, method='ranked')  

print(f'Pearson:  {pearson:.4f}')  
print(f'Spearman: {spearman:.4f}')  
```  

```  
$ python correlation.py  
Pearson:  0.9882  
Spearman: 1.0000  
```  

The farther a planet is from the Sun, the longer its orbit, always. Spearman is  
therefore exactly 1. Pearson is slightly lower because the relationship is a  
curve, not a straight line.  

  
## Statistics from a CSV file  

Real data usually comes from files. The `data/age_income.csv` file contains the  
age and yearly income of 22 people:  

```csv  
Name,Age,Income  
Rob,27,60000  
Michael,29,66000  
Mohan,29,61000  
John,28,60000  
Peter,42,150000  
Roman,39,155000  
David,41,160000  
Andrea,38,162000  
Brad,36,156000  
Angelina,35,130000  
Donald,37,137000  
Tom,26,45000  
Arnold,27,48000  
Jared,28,51000  
Stark,29,49500  
Ranbir,32,53000  
Stefan,40,65000  
Patrik,41,63000  
Nick,43,94000  
Alia,39,80000  
Sid,41,112000  
Abdul,39,58000  
```  

We read the columns into two lists and compute their correlation. Values from  
a CSV file are strings, so they must be converted with `int`.  

```python  
import csv  
import statistics  

ages = []  
incomes = []  

with open('data/age_income.csv', newline='') as f:  
    reader = csv.DictReader(f)  
    for row in reader:  
        ages.append(int(row['Age']))  
        incomes.append(int(row['Income']))  

r = statistics.correlation(ages, incomes)  
print(f'records: {len(ages)}')  
print(f'r = {r:.2f}')  
```  

```  
$ python csv_corr.py  
records: 22  
r = 0.61  
```  

A value of 0.61 is a moderate positive correlation: older people in this  
dataset tend to earn more, but with many exceptions.  

  
## Statistics from a JSON file  

The `data/employees.json` file contains a list of employees:  

```json  
[  
    {  
        "name": "John Doe",  
        "email": "john.doe@example.com",  
        "salary": 2380  
    },  
    {  
        "name": "Roger Roe",  
        "email": "roger.roe@example.com",  
        "salary": 980  
    },  
    {  
        "name": "Paul Novak",  
        "email": "paul.novak@example.com",  
        "salary": 1050  
    },  
    {  
        "name": "Lucia Williams",  
        "email": "lucia.williams@example.com",  
        "salary": 1970  
    },  
    {  
        "name": "Peter Novotny",  
        "email": "peter.novotny@example.com",  
        "salary": 2230  
    },  
    {  
        "name": "Samuel Green",  
        "email": "samuel.green@example.com",  
        "salary": 890  
    },  
    {  
        "name": "Saul Peterson",  
        "email": "saul.peterson@example.com",  
        "salary": 990  
    },  
    {  
        "name": "Walter Smith",  
        "email": "walter.smith@example.com",  
        "salary": 1180  
    },  
    {  
        "name": "Paul Smith",  
        "email": "paul.smith@example.com",  
        "salary": 2130  
    },  
    {  
        "name": "Martin Meszaros",  
        "email": "martin.meszaros@example.com",  
        "salary": 890  
    }  
]  
```  

`json.load` turns the file into a list of dictionaries. A list comprehension  
then picks out the salaries.  

```python  
import json  
import statistics  

with open('data/employees.json') as f:  
    employees = json.load(f)  

salaries = [e['salary'] for e in employees]  

print(f'count:  {len(salaries)}')  
print(f'min:    {min(salaries)}')  
print(f'max:    {max(salaries)}')  
print(f'mean:   {statistics.mean(salaries)}')  
print(f'median: {statistics.median(salaries)}')  
print(f'stdev:  {statistics.stdev(salaries):.2f}')  

avg = statistics.mean(salaries)  
above = [e['name'] for e in employees if e['salary'] > avg]  
print('above average:', above)  
```  

```  
$ python json_stats.py  
count:  10  
min:    890  
max:    2380  
mean:   1469  
median: 1115.0  
stdev:  623.17  
above average: ['John Doe', 'Lucia Williams', 'Peter Novotny', 'Paul Smith']  
```  

  
## Linear regression  

Correlation tells us *whether* two variables are related. Linear regression  
goes a step further: it finds the straight line that best describes the  
relationship, so we can use it to make predictions.  

The line has the equation `y = slope * x + intercept`:  

- `y` is the *dependent variable*, the value we want to predict (income).  
- `x` is the *independent variable*, the value we predict from (age).  
- `slope` says how much `y` changes when `x` grows by one. A positive slope  
  means `y` grows with `x`.  
- `intercept` is the value of `y` when `x` is 0.  

The best line is found with the *least squares* method. For each point, we  
measure the vertical distance between the actual value and the line, called  
the *error* or *residual*. The best line is the one where the sum of the  
squared errors is the smallest. As with variance, squaring stops positive and  
negative errors from cancelling out.  

```python  
import csv  
import statistics  

ages = []  
incomes = []  

with open('data/age_income.csv', newline='') as f:  
    for row in csv.DictReader(f):  
        ages.append(int(row['Age']))  
        incomes.append(int(row['Income']))  

slope, intercept = statistics.linear_regression(ages, incomes)  
print(f'slope:     {slope:.0f}')  
print(f'intercept: {intercept:.0f}')  

for age in (30, 40):  
    print(f'predicted income at {age}: {slope * age + intercept:.0f}')  
```  

```  
$ python regression.py  
slope:     4550  
intercept: -66817  
predicted income at 30: 69690  
predicted income at 40: 115192  
```  

The model says that each extra year of age adds about $4,550 of income. The  
intercept is negative, which would mean a newborn has a negative income. This  
is not an error: the line is only meaningful within the range of the data, here  
ages 26 to 43.  

  
## Visualizing the regression  

A chart shows how well the line fits the data. The example uses the  
third-party `matplotlib` library, which must be installed first:  

```  
$ pip install matplotlib  
```  

```python  
import csv  
import statistics  
import matplotlib.pyplot as plt  

ages = []  
incomes = []  

with open('data/age_income.csv', newline='') as f:  
    for row in csv.DictReader(f):  
        ages.append(int(row['Age']))  
        incomes.append(int(row['Income']))  

slope, intercept = statistics.linear_regression(ages, incomes)  

line_x = [min(ages), max(ages)]  
line_y = [slope * x + intercept for x in line_x]  

plt.scatter(ages, incomes, label='Actual income')  
plt.plot(line_x, line_y, color='red', label='Regression line')  
plt.xlabel('Age')  
plt.ylabel('Income ($)')  
plt.title('Age vs. income')  
plt.legend()  
plt.show()  
```  

Two points are enough to draw a straight line, so we compute the line only at  
the youngest and oldest age.  

The chart reveals something the numbers did not: the people over 35 split into  
two groups, one earning around $150,000 and one around $60,000. A single  
straight line describes neither group well, which is why the correlation was  
only 0.61. Always look at your data before trusting a statistic.  

  
## Exercises  

1. Add a fifth subject with its own weight to the weighted mean example. Make  
   sure the weights still add up to 1.  
2. From `data/employees.json`, print the employees whose salary is more than  
   one standard deviation above the mean.  
3. Use the regression from `data/age_income.csv` to predict the income of a  
   35-year-old. Then find the person aged 35 in the file and compare.  
4. Compute the Spearman correlation of age and income and compare it with the  
   Pearson value of 0.61.  
5. A cyclist rides up a hill at 12 km/h and down the same road at 36 km/h.  
   Compute the average speed with both the arithmetic and the harmonic mean.  
   Which one is correct?  
6. IQ scores have a mean of 100 and a standard deviation of 15. What share of  
   people have an IQ above 130? What IQ do you need to be in the top 2%?
