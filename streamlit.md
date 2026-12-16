# Streamlit  

Streamlit is an open-source Python library for turning Python scripts into  
interactive web applications. You do not need HTML, CSS, or JavaScript: you write  
normal Python, save the file, and Streamlit displays the result in a browser tab.  

Streamlit is popular for dashboards, data exploration, machine-learning demos,  
internal tools, and AI chat prototypes. This guide is for beginners. We start with  
one line of output and build up to a complete interactive dashboard, one small  
step at a time.  

> **Note:** This guide is updated for Streamlit 1.68 (December 2026).  

## What is Streamlit?  

- **Easy to learn:** A useful app can be a few lines of Python.  
- **Interactive widgets:** Sliders, buttons, text boxes, checkboxes, and file  
  uploaders are built in.  
- **Reactive:** When the user changes an input, Streamlit reruns the script and  
  updates the page automatically.  
- **Works with your data tools:** It integrates nicely with Pandas, NumPy,  
  Matplotlib, Plotly, Scikit-learn, and SQL databases.  
- **Easy to share:** A Streamlit app runs in a web browser and can be deployed  
  for other people to use.  

### What is a dashboard?  

A *dashboard* is a screen that shows the most important numbers and charts for a  
topic in one place. For example, a sales dashboard might show total revenue, the  
best-selling products, a chart of sales over time, and a filter for choosing a  
region.  

A Streamlit app does not have to be a dashboard. It can also be a form, a quiz, a  
chat interface, a data cleaner, or a small tool for your team. Dashboards are just  
one of the most common uses.  

## Install Streamlit  

Streamlit 1.68 requires **Python 3.11 or newer**.  

Open a terminal in a new project folder and create a virtual environment. A  
virtual environment keeps the packages for this project separate from the rest of  
your computer.  

```bash  
mkdir my_streamlit_app  
cd my_streamlit_app  
python -m venv .venv  
```  

Activate the virtual environment:  

```bash  
# macOS and Linux  
source .venv/bin/activate  

# Windows (PowerShell)  
.venv\Scripts\Activate.ps1  

# Windows (Command Prompt)  
.venv\Scripts\activate.bat  
```  

Install Streamlit:  

```bash  
pip install streamlit  
```  

Later sections also use Pandas, NumPy, Matplotlib, and Plotly. You can install  
them now so that every example in this guide works:  

```bash  
pip install pandas numpy matplotlib plotly  
```  

Check that Streamlit is installed:  

```bash  
streamlit --version  
```  

Want to see what Streamlit can do before writing code? Run the built-in demo:  

```bash  
streamlit hello  
```  

Press `Ctrl+C` in the terminal to stop it.  

## Your first app  

Create a file called `app.py` in your project folder:  

```python  
import streamlit as st  

st.title("My first Streamlit app")  
st.write("Hello! This page was made with pure Python.")  
```  

Run it from the terminal:  

```bash  
streamlit run app.py  
```  

Streamlit starts a local web server and usually opens your browser at  
`http://localhost:8501`. If the browser does not open automatically, copy that  
address into your browser. Keep the terminal running while you use the app, and  
press `Ctrl+C` to stop it.  

### What happened?  

Your Python file was executed from top to bottom. Each `st` command drew  
something on the page:  

- `import streamlit as st` imports Streamlit. `st` is the usual short name.  
- `st.title(...)` displays a large heading.  
- `st.write(...)` displays text — and many other things, such as tables, lists,  
  and charts.  

Try changing the title and saving the file. Streamlit detects the change and  
offers to rerun the app. Click **Rerun** (or press `R`) to see the new result.  

> **Important:** `print("Hello")` writes to the terminal, not to the browser.  
> Use `st.write("Hello")` when you want the user to see something.  

## Text, Markdown, and messages  

Streamlit has commands for plain text, headings, Markdown, code, and colored  
messages.  

```python  
import streamlit as st  

st.title("My Streamlit Notebook")  
st.header("A big section heading")  
st.subheader("A smaller heading")  

st.write("st.write can display text, numbers, lists, tables, and more.")  
st.markdown(  
    "Markdown works too: **bold**, *italic*, `code`, "  
    "and [links](https://streamlit.io)."  
)  
st.caption("Small text, useful for notes and image credits.")  

st.divider()  
st.code("print('Hello from a code block')", language="python")  
```  

Colored messages are a quick way to give feedback:  

```python  
import streamlit as st  

st.success("Saved successfully!")  
st.info("This is a neutral information message.")  
st.warning("Careful — something needs your attention.")  
st.error("Something went wrong.")  
```  

`st.markdown` supports the Markdown you may already know: headings, lists,  
tables, links, bold, italics, and code blocks.  

## Inputs: make your app interactive  

Widgets are the input elements of a Streamlit app. Each widget returns a normal  
Python value — a string, a number, a boolean, or a selected option.  

The important idea is this: **when the user changes a widget, Streamlit reruns  
the script from the top.** The widget keeps its new value, and your code uses it  
to draw an updated page. We look at reruns more closely in the next section.  

### Text input  

```python  
import streamlit as st  

st.title("👋 Hello, you!")  
name = st.text_input("What is your name?")  

if name:  
    st.success(f"Nice to meet you, {name}!")  
else:  
    st.info("Type your name above and press Enter.")  
```  

`st.text_input` returns a string. At first it returns `""` (an empty string), so  
the `else` branch shows a hint. When you type a name and press Enter, the script  
reruns with the new value, and `if name:` becomes true.  

**Try it:** Add a second input for a favorite color and include it in the  
greeting.  

### Numbers: slider and number input  

```python  
import streamlit as st  

st.title("🍕 Pizza Party Calculator")  

people = st.slider("How many people?", min_value=1, max_value=20, value=4)  
pizzas = st.number_input("How many pizzas?", min_value=1, max_value=20, value=2)  

slices = pizzas * 8  
per_person = slices / people  
st.write(  
    f"{pizzas} pizzas give us **{slices} slices** — "  
    f"about **{per_person:.1f}** per person."  
)  
```  

`st.slider` is great when the user should choose a value from a range.  
`st.number_input` is better when the user types an exact number. Both return  
numbers that you can calculate with directly.  

### Choices: selectbox, radio, checkbox, and toggle  

```python  
import streamlit as st  

st.title("🎬 Movie Night")  

genre = st.selectbox(  
    "Pick a genre",  
    ["Comedy", "Science fiction", "Animation", "Mystery"],  
)  
snack = st.radio(  
    "Pick a snack",  
    ["Popcorn", "Nachos", "Fruit"],  
    horizontal=True,  
)  
drink = st.checkbox("Add a drink")  
cinema_mode = st.toggle("Cinema mode")  

if cinema_mode:  
    st.write("🍿 Lights off, volume up!")  
else:  
    st.write("💡 Lights on, cozy and bright.")  

st.write(f"Tonight's plan: a **{genre.lower()}** movie with **{snack.lower()}**.")  
if drink:  
    st.write("🥤 Drink included.")  
```  

- `st.selectbox` returns the chosen option from a dropdown.  
- `st.radio` returns one option from a list. `horizontal=True` places the options  
  in a row.  
- `st.checkbox` returns `True` or `False`.  
- `st.toggle` also returns `True` or `False`; it simply looks like a switch.  

### Buttons  

A button returns `True` only on the rerun caused by clicking it. On other reruns  
it returns `False`.  

```python  
import random  
import streamlit as st  

st.title("🎲 Lucky Number")  

if st.button("Give me a lucky number", type="primary"):  
    st.balloons()  
    st.write(f"Your lucky number is **{random.randint(1, 100)}**.")  
else:  
    st.write("Press the button and see what the universe says.")  
```  

`type="primary"` gives the button a highlighted style. `st.balloons()` is a  
small celebration animation — fun, and also a reminder that you can call normal  
Python code inside an `if` block.  

## Reruns: the big idea behind Streamlit  

Every time you click a button, move a slider, or submit a text box, Streamlit  
reruns your script **from the top to the bottom**. This is called a *rerun*.  

Why does Streamlit work this way? Because it keeps your app simple: there is no  
hidden state in your code beyond what you explicitly store. The page is always  
drawn from the current Python values.  

Look at this small counter:  

```python  
import streamlit as st  

st.title("Click counter (the broken version)")  

clicks = 0  
if st.button("Click me"):  
    clicks += 1  

st.write(f"Clicks: {clicks}")  
```  

Click the button a few times. The counter never goes above 1. Why?  

1. You click the button.  
2. Streamlit reruns the script from the top.  
3. `clicks = 0` runs again and resets the number.  
4. The button is `True` on this rerun, so `clicks` becomes 1.  
5. On the next click, everything starts from zero again.  

Widget values — such as text typed in a text box — are remembered by Streamlit.  
Ordinary Python variables are not. To remember our own values between reruns, we  
need **Session State**.  

You can also trigger a rerun on purpose with `st.rerun()`. We will use it later,  
for example right after clearing a list.  

## Session State: remember values between reruns  

`st.session_state` is a dictionary-like object that stores values for one user  
session. A session is one browser tab connected to the app. Session State  
survives reruns, but it is reset when the browser tab is refreshed or a new tab  
is opened. It is also cleared when "Clear cache" is used from the app menu  
followed by a rerun.  

The usual pattern is to initialize a value once, then read and update it:  

```python  
import streamlit as st  

st.title("Click counter (fixed)")  

if "clicks" not in st.session_state:  
    st.session_state.clicks = 0  

if st.button("Click me"):  
    st.session_state.clicks += 1  

st.write(f"Clicks: {st.session_state.clicks}")  
```  

Now the script resets ordinary variables on every rerun, but  
`st.session_state.clicks` stays alive. The counter works.  

You can use either `st.session_state.clicks` (attribute style) or  
`st.session_state["clicks"]` (dictionary style). Both are common.  

### Mini project: Movie Watchlist  

Let's put Session State to work. This app stores a list of movies, adds new  
movies, and clears the list.  

```python  
import streamlit as st  

st.title("🍿 Movie Watchlist")  

if "movies" not in st.session_state:  
    st.session_state.movies = []  

with st.form("watchlist_form", clear_on_submit=True):  
    movie = st.text_input("Movie title", placeholder="e.g. The Matrix")  
    add_movie = st.form_submit_button("Add movie")  

if add_movie:  
    if movie.strip():  
        st.session_state.movies.append(movie.strip())  
    else:  
        st.warning("Please enter a movie title.")  

if st.session_state.movies:  
    st.write(f"**{len(st.session_state.movies)}** movie(s) on your watchlist:")  
    for number, title in enumerate(st.session_state.movies, start=1):  
        st.write(f"{number}. {title}")  

    if st.button("Clear watchlist"):  
        st.session_state.movies = []  
        st.rerun()  
else:  
    st.caption("Your watchlist is empty. Add your first movie above!")  
```  

What is new here?  

- `st.session_state.movies` is a list, so it can grow and shrink between reruns.  
- `st.form(...)` groups the text box and the submit button. The app waits until  
  you press **Add movie** instead of rerunning on every change.  
- `clear_on_submit=True` empties the text box after the form is submitted.  
- `st.rerun()` runs the script again immediately after clearing the list, so the  
  empty-state message appears right away.  

**Try it:** Add a "Remove last movie" button. Hint: use  
`st.session_state.movies.pop()`.  

> **Tip:** If you give a widget a `key`, Streamlit stores its value in Session  
> State under that key. For example, `st.text_input("Name", key="name")` lets  
> you read the value later as `st.session_state.name`.  

## Forms and callbacks  

### Forms  

A form batches several inputs together. Nothing inside the form is sent to  
Python until the user presses the form's submit button. This is useful for  
registration forms, orders, surveys, and settings panels.  

```python  
import streamlit as st  

st.title("🍕 Pizza Order")  

prices = {"Small": 8, "Medium": 11, "Large": 14}  

with st.form("pizza_order"):  
    name = st.text_input("Your name")  
    size = st.radio("Size", ["Small", "Medium", "Large"], horizontal=True)  
    toppings = st.multiselect(  
        "Extra toppings",  
        ["Mushrooms", "Olives", "Peppers", "Pineapple", "Onion"],  
    )  
    quantity = st.number_input(  
        "How many pizzas?", min_value=1, max_value=10, value=1  
    )  
    submitted = st.form_submit_button("Place order")  

if submitted:  
    if not name.strip():  
        st.warning("Please enter your name.")  
    else:  
        topping_text = ", ".join(toppings) if toppings else "plain cheese"  
        total = quantity * (prices[size] + 1.5 * len(toppings))  
        st.success(  
            f"Thanks {name.strip()}! {quantity} × {size} pizza with "  
            f"{topping_text} — total **${total:.2f}**. 🛵"  
        )  
```  

`st.form_submit_button` works like `st.button`, but it submits the whole form.  
Inside a form, only `st.form_submit_button` can have a callback.  

### Callbacks  

A callback is a function that runs **before** the rest of the script when a  
widget changes. Widgets like `st.button` accept `on_click`, and many input  
widgets accept `on_change`.  

```python  
import streamlit as st  

st.title("🎁 Gift counter")  

if "gifts" not in st.session_state:  
    st.session_state.gifts = 0  


def add_gift():  
    st.session_state.gifts += 1  


st.button("Add a gift", on_click=add_gift)  
st.metric("Gifts collected", st.session_state.gifts)  
```  

When you click the button, `add_gift` runs first and increases the value in  
Session State. Then Streamlit reruns the script and displays the new total.  
Callbacks are optional; many apps are easier to read without them.  

## More widgets to explore  

Streamlit has a few newer widgets that are fun and useful. `st.pills` and  
`st.segmented_control` are compact ways to choose an option (or several with  
`selection_mode="multi"`).  

```python  
import streamlit as st  

st.title("🌤️ Daily check-in")  

mood = st.pills(  
    "Mood",  
    ["😊 Happy", "😐 Okay", "😴 Tired", "🤩 Excited"],  
    default="😊 Happy",  
    required=True,  
)  
energy = st.segmented_control(  
    "Energy",  
    ["Low", "Medium", "High"],  
    default="Medium",  
    required=True,  
)  
color = st.color_picker("Color of the day", "#f4a261")  
day = st.date_input("Date")  

st.write(f"On **{day}** you felt **{mood}** with **{energy}** energy.")  
st.caption(f"Your color of the day: {color}")  
```  

Other useful widgets:  

- `st.multiselect` selects several options from a list.  
- `st.text_area` is a larger multi-line text box.  
- `st.number_input` with `step=` controls numeric increments.  
- `st.time_input` chooses a time.  
- `st.download_button` lets the user download a file.  

## DataFrames: show and filter data  

Pandas DataFrames are the most common way to display tables in Streamlit.  

> **Note about file paths:** The examples below use  
> `pd.read_csv("data/products.csv")`. That path works when you run  
> `streamlit run app.py` from the root of this repository. If your CSV file is in  
> the same folder as `app.py`, use `"products.csv"` instead. File paths are  
> relative to the folder where you start Streamlit, not to the Python file.  

Streamlit has two main ways to display a table:  

- `st.dataframe` is interactive: users can scroll, sort, search, and resize  
  columns. Use it for most tables, especially larger ones.  
- `st.table` shows a static table. It is nice for a small summary that should  
  look the same for everyone.  

```python  
import pandas as pd  
import streamlit as st  

st.title("📦 Products data")  
df = pd.read_csv("data/products.csv")  

st.write(f"The file has **{len(df)} rows** and **{len(df.columns)} columns**.")  

st.subheader("Interactive table")  
st.dataframe(df.head(10), hide_index=True)  

n = st.slider("Number of rows in the static table", 3, len(df), value=5)  
st.subheader("Static table")  
st.table(df.head(n))  
```  

`hide_index=True` hides the DataFrame's numeric index column, which usually  
looks cleaner.  

To filter data, combine a widget with normal Pandas code:  

```python  
import pandas as pd  
import streamlit as st  

st.title("📦 Filter products by category")  
df = pd.read_csv("data/products.csv")  

category = st.selectbox("Choose a category", sorted(df["category"].unique()))  
filtered = df[df["category"] == category]  

st.write(f"Found **{len(filtered)}** products in **{category}**.")  
st.dataframe(filtered, hide_index=True)  
```  

We will build a full version of this dashboard soon.  

### Let users edit a table  

`st.data_editor` returns an editable table. Users can change cells, and with  
`num_rows="dynamic"` they can also add and remove rows.  

```python  
import pandas as pd  
import streamlit as st  

st.title("✏️ Edit your snack list")  

snacks = pd.DataFrame(  
    {  
        "Snack": ["Popcorn", "Nachos", "Chocolate"],  
        "Quantity": [2, 1, 3],  
        "Bought": [False, False, False],  
    }  
)  

edited = st.data_editor(snacks, num_rows="dynamic")  
st.write(f"Total items on the list: **{edited['Quantity'].sum()}**")  
```  

## Layout: sidebars, columns, tabs, and expanders  

Streamlit arranges elements from top to bottom by default. You can organize them  
into sidebars, columns, tabs, and expandable sections.  

### Sidebar  

Use `with st.sidebar:` to put controls or text in the sidebar. The sidebar is  
great for filters and settings that affect the main page.  

```python  
import streamlit as st  

st.title("🧳 Trip budget")  

with st.sidebar:  
    st.header("Trip settings")  
    days = st.slider("How many days?", 1, 14, 5)  
    daily_budget = st.number_input(  
        "Daily budget (€)", min_value=10, value=60, step=10  
    )  

total = days * daily_budget  
st.metric("Total budget", f"€{total:,}")  
st.write(f"This plan covers **{days} days** at **€{daily_budget}** per day.")  
```  

### Columns and metrics  

`st.columns` creates side-by-side columns. `st.metric` displays a big number with  
an optional change indicator.  

```python  
import streamlit as st  

st.title("📊 Quick stats")  

col1, col2, col3 = st.columns(3)  
col1.metric("Revenue", "$12,400", "+8%")  
col2.metric("Orders", "320", "+12")  
col3.metric("Returns", "14", "-3", delta_color="inverse")  
```  

`delta_color="inverse"` means a negative change is shown in green — useful when  
a decrease is good, such as fewer returns.  

### Tabs and expanders  

`st.tabs` shows one panel at a time. `st.expander` hides content until the user  
clicks it. Both help keep a busy page tidy.  

```python  
import pandas as pd  
import streamlit as st  

st.title("📚 Tabs and expanders")  
df = pd.read_csv("data/products.csv")  

tab1, tab2 = st.tabs(["Chart", "Data"])  

with tab1:  
    by_category = df.groupby("category", as_index=False)["units_in_stock"].sum()  
    st.bar_chart(by_category, x="category", y="units_in_stock")  

with tab2:  
    with st.expander("Show raw data"):  
        st.dataframe(df, hide_index=True)  
```  

`st.container(border=True)` also gives you a simple bordered card for grouping  
related elements. The `layout="wide"` option of `st.set_page_config` makes the  
whole app use more of the browser width.  

> **New in Streamlit 1.67:** `st.grid` creates a responsive grid of cards or  
> tiles that automatically wraps on narrower screens. It is handy for galleries  
> and metric cards; `st.columns` is still the simplest choice for a fixed row of  
> columns.  

## Mini project: Product Explorer dashboard  

Now let's combine what we have learned into a real interactive dashboard. It  
reads `data/products.csv`, lets the user filter by category and price, shows  
summary metrics, and draws a chart.  

```python  
import pandas as pd  
import streamlit as st  

st.set_page_config(page_title="Product Explorer", page_icon="📦", layout="wide")  
st.title("📦 Product Explorer")  

df = pd.read_csv("data/products.csv")  

with st.sidebar:  
    st.header("Filters")  
    category = st.selectbox(  
        "Category", ["All"] + sorted(df["category"].unique())  
    )  
    max_price = st.slider(  
        "Maximum price ($)",  
        min_value=0,  
        max_value=int(df["unit_price"].max()) + 1,  
        value=50,  
    )  

if category == "All":  
    filtered = df[df["unit_price"] <= max_price]  
else:  
    filtered = df[  
        (df["category"] == category) & (df["unit_price"] <= max_price)  
    ]  

if filtered.empty:  
    st.warning(  
        "No products match these filters. Try a higher price or another category."  
    )  
    st.stop()  

col1, col2, col3 = st.columns(3)  
col1.metric("Products", len(filtered))  
col2.metric("Average price", f"${filtered['unit_price'].mean():.2f}")  
col3.metric(  
    "Stock value",  
    f"${(filtered['unit_price'] * filtered['units_in_stock']).sum():,.0f}",  
)  

st.subheader("Matching products")  
st.dataframe(filtered, hide_index=True)  

st.subheader("Top 10 products by stock value")  
top_products = (  
    filtered.assign(  
        stock_value=filtered["unit_price"] * filtered["units_in_stock"]  
    )  
    .nlargest(10, "stock_value")  
)  
st.bar_chart(  
    top_products,  
    x="product_name",  
    y="stock_value",  
    horizontal=True,  
)  

st.download_button(  
    "Download filtered data as CSV",  
    data=filtered.to_csv(index=False).encode("utf-8"),  
    file_name="filtered_products.csv",  
    mime="text/csv",  
)  
```  

Things to notice:  

- `st.set_page_config` sets the browser tab title, icon, and page layout. It is  
  usually placed near the top of the entrypoint file; later calls can override  
  the settings it defines.  
- The sidebar contains all filter controls.  
- `st.stop()` ends the script early when there are no matching products, which  
  prevents empty charts and division errors.  
- `filtered.assign(...)` creates a temporary column for the chart, and  
  `.nlargest(10, "stock_value")` keeps the ten most valuable products.  
- `st.download_button` lets the user export the filtered table as a CSV file.  

**Try it:** Add a search box for the product name, or a slider for the minimum  
number of units in stock.  

## Charts  

Streamlit can draw charts in three ways:  

1. **Built-in charts** such as `st.line_chart`, `st.bar_chart`, `st.area_chart`,  
   and `st.map`. They are the quickest option.  
2. **Matplotlib** for full control over classic plots, displayed with  
   `st.pyplot`.  
3. **Plotly** for rich interactive charts, displayed with `st.plotly_chart`.  

### Line chart  

```python  
import pandas as pd  
import streamlit as st  

st.title("🍋 Lemonade sales")  

sales = pd.DataFrame(  
    {  
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],  
        "Lemonade": [12, 15, 11, 20, 26, 38, 35],  
        "Iced tea": [8, 10, 12, 16, 18, 24, 22],  
    }  
)  

st.line_chart(sales, x="Day", y=["Lemonade", "Iced tea"])  
```  

A line chart is good for showing how values change over time. Passing a list to  
`y` draws several lines.  

### Bar chart  

```python  
import pandas as pd  
import streamlit as st  

st.title("🍕 Favorite pizza toppings")  

votes = pd.DataFrame(  
    {  
        "Topping": ["Mushrooms", "Pepperoni", "Olives", "Peppers", "Pineapple"],  
        "Votes": [18, 35, 12, 21, 9],  
    }  
)  

st.bar_chart(votes, x="Topping", y="Votes")  
```  

Bar charts are useful for comparing categories.  

### Area chart  

```python  
import pandas as pd  
import streamlit as st  

st.title("🔋 Phone battery during a hike")  

battery = pd.DataFrame(  
    {  
        "Hour": [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18],  
        "Battery %": [100, 96, 90, 82, 75, 68, 55, 44, 36, 28, 20],  
    }  
)  

st.area_chart(battery, x="Hour", y="Battery %")  
```  

An area chart is a line chart with the area below the line filled in. It works  
well for totals and levels over time.  

### Map chart  

`st.map` plots latitude and longitude points on an interactive map. It looks for  
columns named `lat` and `lon` by default, or you can name them explicitly.  

```python  
import pandas as pd  
import streamlit as st  

st.title("🗺️ Cities on my travel wishlist")  

cities = pd.DataFrame(  
    {  
        "City": ["Prague", "Paris", "Rome", "Barcelona", "Vienna"],  
        "lat": [50.0755, 48.8566, 41.9028, 41.3874, 48.2082],  
        "lon": [14.4378, 2.3522, 12.4964, 2.1686, 16.3738],  
    }  
)  

st.map(cities, latitude="lat", longitude="lon", size=20000)  
```  

### Histogram with Matplotlib  

Install Matplotlib with `pip install matplotlib`. Create a figure with  
`fig, ax = plt.subplots()`, draw on `ax`, then pass `fig` to `st.pyplot`.  

```python  
import matplotlib.pyplot as plt  
import numpy as np  
import streamlit as st  

st.title("📊 Test score distribution")  

scores = np.random.default_rng(42).normal(loc=72, scale=12, size=300).clip(0, 100)  

fig, ax = plt.subplots()  
ax.hist(scores, bins=15, color="#4c78a8", edgecolor="white")  
ax.set_xlabel("Score")  
ax.set_ylabel("Number of students")  
ax.set_title("Distribution of test scores")  
st.pyplot(fig)  
```  

Use `default_rng(42)` to create reproducible random numbers: the same seed gives  
the same chart every time. Do not call `plt.show()`; `st.pyplot(fig)` displays  
the figure in the app.  

### Scatter plot with Matplotlib  

```python  
import matplotlib.pyplot as plt  
import numpy as np  
import streamlit as st  

st.title("📈 Study time vs score")  

hours = np.array([1, 2, 2.5, 3, 4, 5, 5.5, 6, 7, 8])  
scores = np.array([45, 52, 55, 61, 66, 72, 75, 80, 88, 92])  

fig, ax = plt.subplots()  
ax.scatter(hours, scores, color="#e76f51")  
ax.set_xlabel("Hours studied")  
ax.set_ylabel("Score")  
ax.set_title("Study time vs test score")  
st.pyplot(fig)  
```  

A scatter plot shows the relationship between two numeric variables.  

### Pie chart with Plotly  

Install Plotly with `pip install plotly`. Plotly charts are interactive: users  
can hover over values, click legend items, and explore the data.  

```python  
import pandas as pd  
import plotly.express as px  
import streamlit as st  

st.title("💰 Where my money goes")  

spending = pd.DataFrame(  
    {  
        "Category": ["Food", "Transport", "Fun", "Books"],  
        "Amount": [120, 45, 80, 35],  
    }  
)  

fig = px.pie(  
    spending,  
    values="Amount",  
    names="Category",  
    title="Monthly spending",  
    hole=0.4,  
)  
st.plotly_chart(fig)  
```  

Streamlit automatically applies its own theme to Plotly charts. Pass  
`theme=None` to `st.plotly_chart` if you prefer Plotly's default look.  

## Uploading and downloading files  

### Upload a CSV file  

`st.file_uploader` lets the user choose a file from their computer. It returns  
`None` until a file is uploaded, and then returns an uploaded file object that  
`pd.read_csv` can read directly.  

```python  
import pandas as pd  
import streamlit as st  

st.title("📤 Upload a CSV file")  

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")  

if uploaded_file is not None:  
    df = pd.read_csv(uploaded_file)  
    st.success(f"Loaded **{len(df)} rows** and **{len(df.columns)} columns**.")  
    st.dataframe(df.head(20), hide_index=True)  
else:  
    st.info("Upload a CSV file to see a preview here.")  
```  

### Upload an Excel file  

Reading `.xlsx` files needs the `openpyxl` package (older `.xls` files also need  
`xlrd`):  

```bash  
pip install openpyxl  
```  

```python  
import pandas as pd  
import streamlit as st  

st.title("📤 Upload an Excel file")  

uploaded_file = st.file_uploader("Choose an Excel file", type=["xlsx"])  

if uploaded_file is not None:  
    df = pd.read_excel(uploaded_file)  
    st.write("Uploaded Excel data:")  
    st.dataframe(df, hide_index=True)  
```  

### Download a file  

`st.download_button` sends a file to the user's browser. For a CSV, convert the  
DataFrame to text and then to bytes with `.encode("utf-8")`.  

```python  
import pandas as pd  
import streamlit as st  

st.title("📥 Download a small table")  

df = pd.DataFrame(  
    {  
        "City": ["Prague", "Paris", "Rome"],  
        "Country": ["Czechia", "France", "Italy"],  
    }  
)  

st.dataframe(df, hide_index=True)  
st.download_button(  
    "Download as CSV",  
    data=df.to_csv(index=False).encode("utf-8"),  
    file_name="cities.csv",  
    mime="text/csv",  
)  
```  

### Interactive example: load a CSV from a URL  

This app loads a CSV from the internet when the user clicks a button. The loaded  
DataFrame is stored in Session State so it stays available when the user moves  
the row slider.  

```python  
import pandas as pd  
import streamlit as st  

st.title("🌐 Load a CSV from the web")  

url = st.text_input(  
    "CSV file URL",  
    "https://raw.githubusercontent.com/plotly/datasets/master/iris.csv",  
)  

if st.button("Load data"):  
    if not url.strip():  
        st.warning("Please enter a URL.")  
    else:  
        with st.spinner("Downloading data..."):  
            try:  
                st.session_state.iris = pd.read_csv(url)  
                st.success("Data loaded successfully!")  
            except Exception as exc:  
                st.error(f"Could not load the data: {exc}")  

if "iris" in st.session_state:  
    df = st.session_state.iris  
    rows = st.slider(  
        "Rows to show",  
        min_value=1,  
        max_value=len(df),  
        value=min(10, len(df)),  
    )  
    st.dataframe(df.head(rows), hide_index=True)  
```  

Only load data from sources you trust. The `try`/`except` block turns a bad URL  
or a network error into a readable message instead of a crash.  

## Caching: avoid repeating slow work  

Because Streamlit reruns the script on every interaction, slow operations such as  
downloading data or querying an API would repeat again and again. The  
`@st.cache_data` decorator stores the result of a function. The next time the  
function is called with the same arguments, Streamlit returns the saved result  
instead of running the function again.  

```python  
import time  
import streamlit as st  

@st.cache_data(show_spinner="Calculating...")  
def slow_square(number):  
    time.sleep(2)  
    return number * number  


st.title("🐢 Slow function, fast reruns")  
number = st.slider("Pick a number", 1, 10, 5)  
result = slow_square(number)  
st.write(f"{number} squared is **{result}**.")  
```  

Move the slider away from 5 and back to 5. The first calculation takes two  
seconds. When you return to a number you already tried, the result appears  
instantly.  

Use `@st.cache_data` for functions that return data: DataFrames, lists, numbers,  
dictionaries, or API responses. It returns a fresh copy each time, which protects  
the cached value from accidental changes. Use `@st.cache_resource` for shared  
resources such as database connections or machine-learning models.  

You can clear the cache with **Clear cache** in the app menu, or call  
`st.cache_data.clear()` in code. By default, cached values are shared by all  
users of the app. If a result should be private to one user session, pass  
`scope="session"` to `@st.cache_data`, or store the value in `st.session_state`.  

## Fragments and dialogs  

### Rerun only part of the app with fragments  

Usually a widget interaction reruns the whole script. For a small part of the  
page that updates often, a *fragment* can rerun by itself. Decorate a function  
with `@st.fragment` and call it like a normal function.  

```python  
from datetime import datetime  
import streamlit as st  

st.title("🕰️ Live clock")  


@st.fragment(run_every=1)  
def show_clock():  
    st.metric("Current time", datetime.now().strftime("%H:%M:%S"))  


show_clock()  
```  

`run_every=1` means "rerun this fragment every second". Only the clock updates;  
the rest of the app is left alone. Fragments are useful for fast dashboards,  
auto-refreshing charts, and expensive parts of an app that should not rerun when  
an unrelated widget changes.  

### Show a pop-up with dialogs  

`@st.dialog` turns a function into a modal dialog. Call the function when you  
want to open the dialog. Only one dialog can be open at a time.  

```python  
import random  
import streamlit as st  

JOKES = [  
    "Why do programmers prefer dark mode? Because light attracts bugs!",  
    "Why did the data scientist break up with the spreadsheet? Too many cells.",  
    "What do you call a fake noodle? An impasta.",  
]  


@st.dialog("😂 Joke of the moment")  
def show_joke():  
    st.write(random.choice(JOKES))  


st.title("Laugh break")  
if st.button("Tell me a joke"):  
    show_joke()  
```  

Dialogs are great for confirmations, details, login forms, and small extra forms  
that should not clutter the main page.  

## Chat-style apps  

Streamlit makes it easy to build chat interfaces with `st.chat_message` and  
`st.chat_input`. Here is a complete chat app with no API key needed: a Magic  
8-Ball that answers yes/no questions.  

```python  
import random  
import streamlit as st  

st.title("🔮 Magic 8-Ball")  

if "messages" not in st.session_state:  
    st.session_state.messages = [  
        {"role": "assistant", "content": "Ask me a yes/no question!"}  
    ]  

for message in st.session_state.messages:  
    with st.chat_message(message["role"]):  
        st.markdown(message["content"])  

prompt = st.chat_input("Ask a yes/no question...")  
if prompt:  
    st.session_state.messages.append({"role": "user", "content": prompt})  
    with st.chat_message("user"):  
        st.markdown(prompt)  

    answers = [  
        "Yes, definitely!",  
        "Ask again later.",  
        "The outlook is good.",  
        "Hmm, I would not count on it.",  
        "My sources say no.",  
        "Absolutely!",  
    ]  
    reply = f"🔮 {random.choice(answers)}"  
    st.session_state.messages.append({"role": "assistant", "content": reply})  
    with st.chat_message("assistant"):  
        st.markdown(reply)  
```  

The conversation is stored in `st.session_state.messages`, so it survives  
reruns. To connect a real AI model, replace the random answer with an API call.  
Keep the API key in `st.secrets`, never directly in your code. Streamlit also has  
`st.write_stream` for streaming text responses and `st.status` for progress  
updates.  

## Multipage apps  

As an app grows, split it into pages. The modern and recommended way is  
`st.navigation` together with `st.Page`. Your entrypoint file defines the pages,  
creates the navigation menu, and runs the selected page.  

Create this folder structure:  

```text  
my_app/  
├── app.py  
├── home.py  
├── dice.py  
└── emojis.py  
```  

**`app.py`:**  

```python  
import streamlit as st  

st.set_page_config(page_title="My Multi-Page App", page_icon="🧭")  

pages = {  
    "Explore": [  
        st.Page("home.py", title="Home", icon="🏠"),  
        st.Page("dice.py", title="Dice Roller", icon="🎲"),  
    ],  
    "Fun": [  
        st.Page("emojis.py", title="Emojis", icon="😀"),  
    ],  
}  

pg = st.navigation(pages)  
pg.run()  
```  

**`home.py`:**  

```python  
import streamlit as st  

st.title("🏠 Home")  
st.write("Welcome! Use the sidebar to move between pages.")  
```  

**`dice.py`:**  

```python  
import random  
import streamlit as st  

st.title("🎲 Dice Roller")  

if "rolls" not in st.session_state:  
    st.session_state.rolls = []  

if st.button("Roll the dice"):  
    st.session_state.rolls.append(random.randint(1, 6))  

if st.session_state.rolls:  
    st.write("Rolls:", " ".join(f"**{roll}**" for roll in st.session_state.rolls))  
else:  
    st.caption("No rolls yet. Press the button!")  
```  

**`emojis.py`:**  

```python  
import streamlit as st  

st.title("😀 Emoji Party")  
emojis = ["😀", "😂", "🥳", "😍", "🤩", "😎", "🤓", "🚀", "🐍", "🎈", "🍕"]  
st.write(" ".join(emojis))  
```  

Run the app from the folder that contains `app.py`:  

```bash  
streamlit run app.py  
```  

Each page is still a normal Streamlit script. Session State is shared across  
pages, so the dice rolls are still there when you switch to another page and come  
back.  

> **Older style:** Older Streamlit apps sometimes use a `pages/` folder next to  
> the main script. Streamlit still supports that automatic `pages/` discovery for  
> existing apps, but new apps should use `st.Page` and `st.navigation` because  
> they give you control over titles, icons, sections, ordering, and visibility.  

You can also pass functions instead of file names to `st.Page`, and use  
`st.Page(..., visibility="hidden")` for pages that should not appear in the  
navigation menu.  

## Configuration and theming  

Streamlit configuration lives in `.streamlit/config.toml` inside your project  
folder. Use it to change colors, fonts, and server options.  

```text  
my_app/  
├── .streamlit/  
│   └── config.toml  
└── app.py  
```  

Example dark theme in **`.streamlit/config.toml`**:  

```toml  
[theme]  
base = "dark"  
primaryColor = "#fbbf24"  
backgroundColor = "#1f2937"  
secondaryBackgroundColor = "#374151"  
textColor = "#f9fafb"  
font = "sans-serif"  
```  

Start your app again with `streamlit run app.py`. If a configuration change does  
not appear, stop the server with `Ctrl+C` and start it again.  

- `base` chooses the built-in light or dark theme as a starting point.  
- `primaryColor` controls buttons, sliders, and highlights.  
- `backgroundColor` and `secondaryBackgroundColor` control page and widget  
  backgrounds.  
- `textColor` controls most text.  
- `font` accepts values such as `"sans-serif"`, `"serif"`, `"monospace"`, or a  
  custom font.  

You can define separate light and dark themes with `[theme.light]` and  
`[theme.dark]` sections; users can then switch between them in the app menu. You  
can also set the page title, icon, and layout in Python with  
`st.set_page_config(page_title=..., page_icon=..., layout="wide")`.  

> **Older style:** You may see `font = "sans serif"` in older examples. Use the  
> CSS-style name `"sans-serif"` with a hyphen.  

## Connecting to a database  

Streamlit can query SQL databases through `st.connection`. It uses SQLAlchemy  
under the hood. Install the SQL extra and a PostgreSQL driver:  

```bash  
pip install "streamlit[sql]" "psycopg[binary]"  
```  

Store the connection details in **`.streamlit/secrets.toml`**. Never put  
passwords directly in your app code.  

```toml  
# .streamlit/secrets.toml  
[connections.postgresql]  
url = "postgresql+psycopg://postgres:postgres@localhost:5432/testdb"  
```  

Add the secrets file to **`.gitignore`** so it is not committed to Git:  

```text  
.streamlit/secrets.toml  
```  

Now create an app that reads the `cars` table:  

```python  
import streamlit as st  

st.title("🚗 Car database explorer")  

try:  
    conn = st.connection("postgresql", type="sql")  
    df = conn.query("SELECT * FROM cars", ttl="10m")  
except Exception as exc:  
    st.error(f"Could not read from the database: {exc}")  
    st.stop()  

brand = st.selectbox("Choose a brand", ["All"] + sorted(df["name"].tolist()))  
shown = df if brand == "All" else df[df["name"] == brand]  

st.dataframe(shown, hide_index=True)  
st.bar_chart(shown, x="name", y="price")  
```  

`st.connection` reads the named section from `secrets.toml`, creates a cached  
connection, and `conn.query` returns a Pandas DataFrame. `ttl="10m"` caches the  
query result for 10 minutes; use `ttl=0` to always fetch fresh data. The example  
assumes the `cars` table from `data/cars_postgres.sql` exists in `testdb`.  

Want to try a database without installing a server? SQLite works with the same  
pattern and needs no separate database driver:  

```toml  
[connections.demo]  
url = "sqlite:///my_data.db"  
```  

Then call `st.connection("demo", type="sql")`. Database connections and models  
are also good candidates for `@st.cache_resource` when you create them yourself.  
Do not use `st.cache_data` on a connection object.  

## Sharing your app  

To share your app with other people:  

1. Keep a `requirements.txt` file in your project with the packages you use:  

   ```text  
   streamlit==1.68.0  
   pandas  
   matplotlib  
   plotly  
   ```  

2. Push the project (not `.streamlit/secrets.toml`) to a GitHub repository.  
3. Deploy it on **Streamlit Community Cloud** at  
   [share.streamlit.io](https://share.streamlit.io), or another hosting service  
   from the Streamlit deployment guides.  
4. Add any secrets in the hosting dashboard's secrets settings.  

Streamlit Community Cloud connects directly to your GitHub repository and lets  
you deploy and manage apps for free. See the official deployment docs at  
[docs.streamlit.io/deploy](https://docs.streamlit.io/deploy) for current details.  

## Common mistakes and troubleshooting  

| Problem | Likely cause and fix |  
|---|---|  
| Running `python app.py` does not start a web app | Use `streamlit run app.py` instead. |  
| `ModuleNotFoundError: No module named 'streamlit'` | Activate the virtual environment and run `pip install streamlit`. |  
| `FileNotFoundError` when reading a CSV | The path is relative to the folder where you run `streamlit run`. Use `data/products.csv` from the repository root, or put the CSV next to `app.py`. |  
| `print()` output does not appear in the browser | `print()` writes to the terminal. Use `st.write()` for the page. |  
| A counter resets or stays at 1 | Ordinary variables reset on every rerun. Store the value in `st.session_state`. |  
| Duplicate widget key error | Give widgets unique `key` values, especially when creating widgets in loops. |  
| App does not update after saving code | Click **Rerun**, press `R`, or enable auto rerun in the app menu. |  
| A widget inside a form does not update immediately | That is normal: forms wait for their submit button. |  
| Port 8501 is already in use | Run `streamlit run app.py --server.port 8502`. |  
| Old examples pass `use_container_width=True` | Most elements stretch by default now; prefer `width="stretch"` when needed. |  
| `st.secrets` file not found | Create `.streamlit/secrets.toml` in the folder where you run Streamlit, and restart the app after creating it. |  
| Password or API key appears in Git | Add `.streamlit/secrets.toml` to `.gitignore` and remove the secret from your repository history. |  

## Practice projects  

Try these small projects to practice what you learned:  

1. **Personal expense tracker** — a form for adding an expense (name, amount,  
   category), a table of expenses, a total metric, and a download button.  
   *Practice: forms, Session State, DataFrames, metrics.*  
2. **Quiz game** — show one question at a time with `st.radio`, check the answer,  
   keep score in Session State, and call `st.balloons()` at the end.  
   *Practice: widgets, buttons, Session State, conditions.*  
3. **Recipe scaler** — choose a recipe and number of servings with a slider,  
   multiply the ingredient amounts, and display them in columns.  
   *Practice: selects, sliders, dictionaries, formatting.*  
4. **CSV explorer** — upload any CSV file, choose columns to filter, show a chart,  
   and download the filtered rows.  
   *Practice: file uploader, Pandas filtering, charts, download button.*  
5. **Movie database multipage app** — a Home page, a searchable movie table, and  
   a favorites page using `st.navigation` and `st.Page`.  
   *Practice: multipage apps, caching, Session State, theming.*  

## Quick reference  

| Task | Streamlit command |  
|---|---|  
| Title and text | `st.title()`, `st.header()`, `st.write()`, `st.markdown()` |  
| Messages | `st.success()`, `st.info()`, `st.warning()`, `st.error()` |  
| Text input | `st.text_input()`, `st.text_area()` |  
| Numbers | `st.slider()`, `st.number_input()` |  
| Choices | `st.selectbox()`, `st.radio()`, `st.multiselect()`, `st.pills()`, `st.segmented_control()` |  
| Boolean | `st.checkbox()`, `st.toggle()` |  
| Buttons | `st.button()`, `st.form_submit_button()`, `st.download_button()` |  
| Data display | `st.dataframe()`, `st.table()`, `st.data_editor()`, `st.metric()` |  
| Charts | `st.line_chart()`, `st.bar_chart()`, `st.area_chart()`, `st.map()`, `st.pyplot()`, `st.plotly_chart()` |  
| Layout | `st.sidebar`, `st.columns()`, `st.tabs()`, `st.expander()`, `st.container()` |  
| Forms and state | `st.form()`, `st.session_state`, `st.rerun()`, `st.stop()` |  
| Performance | `@st.cache_data`, `@st.fragment` |  
| Dialogs and navigation | `@st.dialog`, `st.navigation()`, `st.Page()` |  
| Files and databases | `st.file_uploader()`, `st.connection()` |  

## Learn more  

- Streamlit documentation: <https://docs.streamlit.io>  
- API reference: <https://docs.streamlit.io/develop/api-reference>  
- Release notes: <https://docs.streamlit.io/develop/quick-reference/release-notes>  
- Community forum: <https://discuss.streamlit.io>  
- App gallery: <https://streamlit.io/gallery>  
