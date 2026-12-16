# Titanic dataset  

The Titanic dataset is a well-known dataset used for data analysis and machine  
learning practice. It contains information about 891 passengers on the Titanic:  
passenger class, name, sex, age, number of siblings/spouses, number of  
parents/children, ticket, fare, cabin, port of embarkation, and whether the  
passenger survived.  

The file is `data/titanic.csv`. Key columns:  

| Column | Meaning |  
|---|---|  
| `PassengerId` | row identifier for each passenger |  
| `Survived` | `1` = survived, `0` = did not survive |  
| `Pclass` | passenger class: 1 (first), 2 (second), 3 (third) |  
| `Name`, `Sex`, `Age` | personal details |  
| `SibSp`, `Parch` | family members aboard |  
| `Fare` | ticket price |  
| `Cabin` | cabin number (often missing) |  
| `Embarked` | port of embarkation (C, Q, S) |  

In this article we practise the basics, filtering, sorting, and grouping on one  
real dataset.  

## Load the data  

Always start by loading the file and looking at the first few rows and the  
shape.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

print(titanic_df.head())  
print(titanic_df.shape)  # (891, 12)  
```  

## Check for missing values  

`isnull().sum()` counts missing values in each column. `isna()` is another name  
for the same check.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

missing = titanic_df.isnull().sum()  
print(missing)  
```  

Interpretation:  

- `Age` has 177 missing values — we do not know the age of some passengers.  
- `Cabin` has 687 missing values — most passengers have no cabin recorded.  
- `Embarked` has 2 missing values.  
- Other columns are complete.  

## Showing all rows (display option)  

By default Pandas shortens long tables. For small datasets you can change  
`display.max_rows`. Be careful: printing all 891 rows is a lot of text. After  
the example, we reset the option so later prints stay short.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

pd.set_option('display.max_rows', None)  # temporary: show all rows  
print(titanic_df)  
pd.reset_option('display.max_rows')      # restore the default  
```  

> **Tip:** Most of the time `head()`, `tail()`, and filtering are more useful  
> than printing a whole dataset.  

## Drop rows without Age set  

If we only need passengers with a known age, `dropna(subset=['Age'])` removes  
rows missing only in `Age`. The Series version `titanic_df['Age'].dropna()` drops  
missing ages from that one column.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

# Number of passengers with a known age  
print(len(titanic_df['Age'].dropna()))  # 714  

# A DataFrame without rows where Age is missing  
with_age = titanic_df.dropna(subset=['Age'])  
print(with_age.shape)  # (714, 12)  
```  

## The ten youngest and oldest passengers  

Sort the passengers with known ages by `Age`, then take the first 10 (`head(10)`)  
and the last 10 (`tail(10)`).  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  
titanic_df = titanic_df.dropna(subset=['Age'])  

sorted_df = titanic_df.sort_values(by='Age')  

print('10 Youngest Passengers:')  
print(sorted_df.head(10)[['Name', 'Age']])  

print('\n10 Oldest Passengers:')  
print(sorted_df.tail(10)[['Name', 'Age']])  
```  

## The ten oldest survivors and non-survivors  

We can filter rows by `Survived` (`1` survived, `0` did not), sort by age in  
descending order, and keep the first ten of each group.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  
titanic_df = titanic_df.dropna(subset=['Age'])  

oldest_survived = (  
    titanic_df[titanic_df['Survived'] == 1]  
    .sort_values(by='Age', ascending=False)  
    .head(10)  
)  
print('10 Oldest Passengers Who Survived:')  
print(oldest_survived[['Name', 'Age']])  

oldest_not_survived = (  
    titanic_df[titanic_df['Survived'] == 0]  
    .sort_values(by='Age', ascending=False)  
    .head(10)  
)  
print('\n10 Oldest Passengers Who Did Not Survive:')  
print(oldest_not_survived[['Name', 'Age']])  
```  

## Grouping by sex  

`groupby('Sex')` splits the passengers into two groups: male and female. We can  
loop over the groups or get one group with `get_group`.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

for name, group in titanic_df.groupby('Sex'):  
    print(f'Group: {name} ({len(group)} passengers)')  
    print(group.head(2)[['Name', 'Age', 'Survived']])  

print('----------------------------------------------------------')  

males = titanic_df.groupby('Sex').get_group('male')  
females = titanic_df.groupby('Sex').get_group('female')  

print(males.head(2)[['Name', 'Age']])  
print(females.head(2)[['Name', 'Age']])  
```  

## Survival rate by gender  

Since `Survived` is `1` for survivors and `0` for non-survivors, the **mean** of  
`Survived` in a group is the survival rate. For example, `0.74` means about 74%  
of that group survived.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

survival_by_gender = titanic_df.groupby('Sex')['Survived'].mean()  
print(survival_by_gender)  
```  

About **74% of women** survived, compared with about **19% of men**. This is  
the most famous pattern in the dataset: "women and children first".  

## Survival rate by passenger class  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

survival_by_class = titanic_df.groupby('Pclass')['Survived'].mean()  
print(survival_by_class)  
```  

First-class passengers had a much higher survival rate (about 63%) than  
third-class passengers (about 24%). Class and location on the ship mattered a  
lot.  

## Survival rate by cabin presence  

Most `Cabin` values are missing. Instead of working with the cabin number, we  
can create a boolean column `HasCabin` that says whether a cabin was recorded.  
Then we group by that new column.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

# True if Cabin is not missing, False if it is missing  
titanic_df['HasCabin'] = titanic_df['Cabin'].notnull()  

survival_by_cabin = titanic_df.groupby('HasCabin')['Survived'].mean()  
print(survival_by_cabin)  
```  

Passengers with a recorded cabin survived at about 67%, compared with about 30%  
for those without. (Cabin presence is related to passenger class and wealth,  
so it is not an independent cause by itself.)  

## Survival rate by age group  

`pd.cut` cuts a continuous numeric column into bins, creating age groups:  
children, teenagers, adults, middle-aged, and seniors. Passengers with missing  
age are not placed in a group (`NaN`) and are skipped by `groupby` by default.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

# Boundaries: 0-12, 12-18, 18-35, 35-60, 60-80  
bins = [0, 12, 18, 35, 60, 80]  
labels = ['Child', 'Teenager', 'Adult', 'Middle-aged', 'Senior']  

titanic_df['AgeGroup'] = pd.cut(titanic_df['Age'], bins=bins, labels=labels)  

survival_by_age_group = titanic_df.groupby('AgeGroup')['Survived'].mean()  
print(survival_by_age_group)  
```  

Children had the highest survival rate in these groups (about 58%), while  
seniors had the lowest (about 23%). Note that bin boundaries are a human choice;  
other boundaries can give a different picture.  

## Survival rate by fare range  

The same `pd.cut` idea works for ticket price (`Fare`). We define fare ranges  
from 0 to 600 and calculate the survival rate in each range.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

fare_bins = [0, 50, 100, 150, 200, 300, 600]  
fare_labels = ['0-50', '51-100', '101-150', '151-200', '201-300', '301+']  

titanic_df['FareRange'] = pd.cut(  
    titanic_df['Fare'],  
    bins=fare_bins,  
    labels=fare_labels,  
)  

survival_by_fare_range = titanic_df.groupby('FareRange')['Survived'].mean()  
print(survival_by_fare_range)  
```  

Survival clearly rises with fare: passengers paying more for their ticket had a  
much better chance of surviving.  

## Bonus: survival by sex and class together  

We already saw that sex and class each matter. We can group by both columns at  
the same time to see the combined pattern.  

```python  
import pandas as pd  

titanic_df = pd.read_csv('data/titanic.csv')  

survival = titanic_df.groupby(['Sex', 'Pclass'])['Survived'].mean()  
print(survival)  
```  

The result has a MultiIndex: `Sex` and `Pclass`. Almost all first-class women  
survived (about 97%), while only about 14% of third-class men survived. This  
shows why looking at two variables together is often more informative than  
looking at one variable alone.  

## Quick summary  

- Load and inspect: `pd.read_csv`, `head()`, `shape`, `isnull().sum()`.  
- Missing values: `dropna(subset=[...])` removes only rows missing in that  
  column.  
- Sorting and filtering combine nicely: filter `Survived == 1`, sort by `Age`,  
  take `.head(10)`.  
- `groupby(...)['Survived'].mean()` gives survival rates per group.  
- Create new boolean columns (`HasCabin`) or binned columns (`pd.cut`) to group  
  by categories you invent.  
- Group by two columns with `groupby(['Sex', 'Pclass'])` to see combined  
  effects.  
