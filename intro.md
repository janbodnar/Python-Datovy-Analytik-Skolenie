# Introduction: data analysis and data roles  

Data analysis is the work of turning raw data into useful answers. Companies  
collect data about sales, customers, production, websites, sensors, and  
messages. By itself, a file full of numbers is not useful. We need people who  
can clean the data, ask good questions, find patterns, and explain what the  
results mean.  

Python is one of the most popular tools for this work. It is readable, it has  
a large collection of data libraries, and the same language can be used from a  
first exploratory script to a production pipeline or an AI application.  

This chapter explains:  

- what **data analysis** is,  
- what a **data analyst**, **data engineer**, **data scientist**, and **AI data  
  engineer** do,  
- how the roles work together,  
- which Python libraries we use in this course, and which ones you may meet  
  later.  

New terms are printed in **bold** when they first appear. You can find all of  
them, with their Slovak names, in the [glossary](#glossary-slovník) at the end  
of the chapter.  

## Data analysis (dátová analýza)  

**Data analysis** is the process of collecting, cleaning, exploring, and  
interpreting data to answer questions and support decisions.  

A typical analysis follows six steps. To make them concrete, we follow one  
example through all of them: a small online shop sold less last month, and the  
manager wants to know why.  

1. **Ask a clear question.** What exactly do we want to know?  
   *Example:* "Why did sales fall in March compared with February?"  
2. **Collect the data.** Find the relevant tables, files, APIs, or logs.  
   *Example:* we export the orders for February and March from the shop  
   database, and the list of products with their prices.  
3. **Clean and prepare the data.** Fix missing values, remove duplicates,  
   convert types, and join related datasets.  
   *Example:* we remove test orders made by employees, convert the order dates  
   from text to dates, and join each order with its product.  
4. **Explore and analyse.** Calculate summaries, compare groups, look for  
   trends, and test ideas.  
   *Example:* we compare sales by product category and by week. Most  
   categories are stable, but sales of shoes dropped by 40 % after 10 March.  
5. **Visualise and communicate.** Show the important results in clear charts  
   or a short report.  
   *Example:* one line chart of weekly shoe sales and two sentences of  
   explanation. On 10 March the delivery fee for shoes was raised.  
6. **Support a decision.** The result should help someone decide or act. Good  
   analysis also says what the data cannot tell us.  
   *Example:* we suggest testing a lower delivery fee. We also say that the  
   data cannot prove the fee was the only cause; a competitor's sale in the  
   same weeks may have played a role too.  

There are four common kinds of analysis. Our example used the first two.  

- **Descriptive analysis:** What happened? For example, monthly sales by  
  region.  
- **Diagnostic analysis:** Why did it happen? For example, which product or  
  customer group caused the drop.  
- **Predictive analysis:** What is likely to happen next? For example, a  
  forecast of next month's demand.  
- **Prescriptive analysis:** What should we do? For example, which price or  
  stock level gives the best result.  

Data analysis is not only making charts. It also means checking whether the  
data is trustworthy, documenting assumptions, and explaining results so that  
people without a technical background can understand them.  

### Privacy and ethics  

Data is often about people: customers, employees, patients. In the EU, personal  
data is protected by the **GDPR** (General Data Protection Regulation). A few  
simple habits help in every data role:  

- use only the data you really need for the question,  
- remove or hide names, emails, and other personal details when you do not  
  need them (this is called **anonymisation**),  
- do not copy personal data to your own computer, a USB stick, or a public  
  service without permission,  
- think about who could be harmed by a wrong or unfair conclusion.  

## The main data roles at a glance  

| Role | Main question | Main focus | Typical output |  
|---|---|---|---|  
| Data analyst | What happened, and why? | Reports, dashboards, business insights | A dashboard or a short report with a recommendation |  
| Data engineer | How do we move and store data reliably? | Pipelines, databases, infrastructure | A data pipeline that fills the data warehouse every night |  
| Data scientist | What will happen, or what should we test? | Statistics, experiments, machine learning | A prediction model or the result of an experiment |  
| AI data engineer | How do we give AI systems trustworthy data? | AI/LLM data pipelines, retrieval, quality and evaluation | A searchable document index for an AI assistant |  

The roles overlap. In a small company, one person may do several of them. In  
a large company, each role is usually a separate team that works closely with  
the others.  

### Data analyst (dátový analytik)  

A **data analyst** turns data into practical insight for business decisions.  
They help managers, product teams, and other colleagues understand what is  
happening and why. This course prepares you for this role.  

Typical tasks:  

- query databases with **SQL** (the language for asking a database questions)  
  to get the needed data,  
- clean, combine, and summarise data in spreadsheets or in Python with  
  `pandas`,  
- build reports and **dashboards** (one page with the most important charts  
  and numbers, updated regularly),  
- find trends, compare groups of customers or products, and explain changes in  
  key numbers,  
- present findings clearly to people who do not work with data every day.  

Important skills include curiosity, carefulness, SQL, basic statistics, data  
visualisation, clear communication, and Python with `pandas`. A data analyst  
often works with data that already exists in a **data warehouse**: a central  
database where a company collects cleaned data from all its systems, prepared  
for reporting.  

### Data engineer (dátový inžinier)  

A **data engineer** builds and maintains the systems that move and store data.  
Data analysts and data scientists need clean, complete, and up-to-date data;  
the data engineer makes sure it arrives reliably.  

Typical tasks:  

- build **data pipelines**: automated chains of steps that take data from one  
  place, change it, and save it somewhere else. A common type is **ETL**  
  (Extract, Transform, Load): *extract* the data from a source, *transform* it  
  (clean, convert, combine), and *load* it into the target database. In  
  **ELT** the data is loaded first and transformed later, inside the warehouse,  
- design databases, data warehouses, and **data lakes** (large storage for raw  
  files of any kind, kept in their original form),  
- connect APIs, files, applications, and streams of events,  
- automate scheduled jobs and monitor failures,  
- protect data quality, security, access permissions, and performance.  

Important skills include SQL, Python, database systems, cloud platforms, data  
modelling, and tools such as Airflow, Prefect, Dagster, dbt, or Spark. A data  
engineer thinks about reliability and scale: what happens when a source  
changes, a job fails, or the amount of data grows ten times larger?  

You already practise a small part of this work in the  
[data transformations](transforms.md) chapter, where we convert data between  
CSV, JSON, XML, Excel, and a database.  

### Data scientist (dátový vedec)  

A **data scientist** uses statistics, experiments, and machine learning to  
answer questions about prediction, uncertainty, and complex patterns. They  
often work on questions such as "Which customers are likely to stop buying  
from us?" (this is called **churn**) or "Does this new button make more  
visitors buy something?" (this share of visitors is called **conversion**).  

Typical tasks:  

- turn a business problem into a statistical or machine-learning problem,  
- design and analyse experiments such as **A/B tests**: half of the visitors  
  see version A of a page, the other half see version B, and we measure which  
  version works better,  
- build and test **prediction models** (programs that learn from past data to  
  estimate a number or a category for new data),  
- measure model quality and explain its limitations,  
- work with engineers to put a model into production.  

Important skills include probability and statistics, machine learning, Python  
(`pandas`, `NumPy`, `scikit-learn`), and knowledge of the business area. The  
difference from a data analyst is a matter of focus: an analyst mostly  
explains what happened and supports decisions with data, while a scientist  
often goes further into experiments, prediction, and modelling. The titles can  
overlap in practice.  

### AI data engineer (dátový inžinier pre AI)  

An **AI data engineer** is a newer role at the intersection of data  
engineering, machine learning, and AI applications. Modern AI systems, such as  
chatbots built on **large language models (LLMs)**, need more than clean  
tables. They also need documents, text, images, search indexes, and test data  
to measure the quality of their answers.  

Two terms are important for this role:  

- An **embedding** is a list of numbers that describes the meaning of a piece  
  of text. Texts with a similar meaning get similar numbers, so a computer can  
  find related texts even when they use different words. Embeddings are stored  
  in a **vector database**.  
- **RAG** (Retrieval-Augmented Generation) is a way to let an AI assistant  
  answer from the company's own documents. First the system *retrieves*  
  (finds) the most relevant pieces of the documents, then the language model  
  *generates* an answer based on them.  

Typical tasks:  

- build data pipelines for AI applications, especially for unstructured data  
  such as documents, emails, web pages, and support tickets,  
- prepare and clean data for training or adjusting AI models,  
- split documents into small pieces (**chunks**), create embeddings, and store  
  them in a vector database (for example `pgvector`, Chroma, Pinecone, or  
  Weaviate) for RAG,  
- manage permissions, privacy, and personal data, and record where each piece  
  of data came from,  
- keep data fresh and monitor the quality of inputs and outputs of AI systems,  
- build test sets of questions and correct answers to measure (**evaluate**)  
  the AI system.  

An AI data engineer needs the same foundations as a data engineer (SQL,  
Python, pipelines, cloud, data quality) plus knowledge of LLM APIs,  
embeddings, vector search, RAG, and AI evaluation. Job descriptions for this  
role vary; you may also see titles such as *AI/ML data engineer* or *LLM data  
engineer*.  

A simple way to see the difference: a classic data engineer moves daily sales  
records into a data warehouse. An AI data engineer makes sure the company's  
product manuals, help pages, and policies are cleaned, indexed, protected, and  
up to date so that an AI assistant can find the right answer.  

## How the roles work together  

Imagine an online shop that wants to keep more of its customers and launch an  
AI support assistant. The picture shows how data flows between the roles:  

```  
                                                    +--> data analyst ----> dashboards, reports  
  orders, payments,      data          data         |  
  inventory systems ---> engineer ---> warehouse ---+  
                         (pipelines)                |  
                                                    +--> data scientist --> models, A/B tests  

  manuals, help pages,   AI data       vector  
  policies ------------> engineer ---> database ------> AI assistant  
                         (chunks,  
                          embeddings)  
```  

1. The **data engineer** builds a reliable pipeline from the order, payment,  
   and inventory systems into the company's data warehouse.  
2. The **data analyst** creates a dashboard and finds that customers often  
   leave after a certain fee is added at checkout.  
3. The **data scientist** builds a churn prediction model and helps design an  
   A/B test for a new checkout page.  
4. The **AI data engineer** prepares the help-centre articles and product  
   manuals for a RAG assistant, with correct permissions, fresh content, and  
   a way to measure answer quality.  

All four roles share important habits: they check data quality, use Python  
and SQL, respect privacy, document their work, and explain results clearly.  

## Why Python for data work?  

Python is a good first language for all these roles because:  

- it is easy to read and learn,  
- one language covers cleaning, analysis, visualisation, web apps, and AI,  
- it has mature libraries and a very large community,  
- it works well together with SQL databases and other tools,  
- scripts can grow from a quick experiment into production code.  

You do not need to be a software engineer to start. Learning Python basics,  
files, functions, and data structures first makes the data libraries much  
easier to use.  

## Python libraries  

No single library does everything. A **library** (or package) is a collection  
of ready-made code that you import into your program. Third-party libraries  
are installed with `pip`, for example:  

```bash  
pip install pandas numpy matplotlib  
```  

Some modules are part of Python's standard library and need no installation;  
they are marked as *(built-in)*.  

### Libraries used in this course  

| Library | What it is used for | Chapter |  
|---|---|---|  
| `numpy` | Fast arrays and numerical math; the foundation for `pandas`, plotting, and machine learning | [NumPy](numpy.md) |  
| `pandas` | Tables of data (`DataFrame`s): reading files, cleaning, filtering, grouping, joining, and summarising | [Pandas](pandas/README.md), [Cleaning data](clean-data.md), [Grouping](groupby.md) |  
| `matplotlib` | The standard plotting library: line, bar, scatter, pie charts, and subplots | [Charts](charts/README.md) |  
| `plotly` | Interactive charts that you can zoom, hover over, and embed in web apps | [Plotly](charts/plotly.md) |  
| `statistics` (built-in) | Basic statistics: mean, median, spread, correlation, and simple regression | [Statistics](statistics.md) |  
| `decimal` (built-in) | Exact decimal arithmetic and rounding rules for prices, invoices, and money | [Decimal](decimal.md) |  
| `csv`, `json` (built-in) | Reading and writing CSV and JSON files | [Data transformations](transforms.md) |  
| `xml.etree.ElementTree` (built-in) | Reading and writing XML files | [Data transformations](transforms.md) |  
| `openpyxl` | Reading and writing Excel `.xlsx` workbooks, formulas, and formatting | [Openpyxl](openpyxl.md) |  
| `jinja2` | Generating HTML pages, reports, and emails from templates | [Data transformations](transforms.md) |  
| `flask` | Small web applications that return data, for example as JSON | [Data transformations](transforms.md) |  
| `faker` | Generating fake names, jobs, addresses, and other realistic test data | [Data transformations](transforms.md) |  
| `sqlite3` (built-in) | A small database stored in one file, good for practice and simple applications | [Data transformations](transforms.md) |  
| `psycopg` | Connecting to a PostgreSQL database (`psycopg2` is common in older projects) | [SQL basics](sql.md), [Psycopg](psycopg.md) |  
| `httpx` | Sending HTTP requests and downloading data from APIs or web pages | [Httpx](web-scrape/httpx.md) |  
| `selectolax` | Fast HTML parsing for extracting text, links, and tables from web pages | [Selectolax](web-scrape/selectolax.md) |  
| `streamlit` | Turning Python scripts into interactive web dashboards | [Streamlit](streamlit.md) |  
| `yfinance` | Downloading stock and market data from Yahoo Finance | [Yfinance](yfinance.md) |  
| `ccxt` | Connecting to crypto exchanges and downloading market data | [Ccxt](ccxt.md), [Binance](binance.md) |  
| `ollama`, `openai`, `transformers` | Running language models locally or calling AI services from Python | [AI](ai.md) |  

Optional chapters cover more libraries: `argparse` for  
[command-line arguments](opt/cli-args.md), `rich` for  
[nicer terminal output](opt/rich.md), `sqlalchemy` for  
[working with databases through Python classes](opt/sql-orm.md), and `tablib`  
for [exporting tables](opt/tablib.md). The `datetime` module (built-in) for  
dates and times appears in many chapters.  

### Libraries for later, by role  

You do not need these in this course. They show where each role usually goes  
next.  

- **Data analyst and data scientist:** `scipy` (advanced statistics and  
  scientific calculations), `scikit-learn` (classic machine learning).  
- **Data engineer:** `apache-airflow`, `prefect`, `dagster` (running and  
  scheduling pipelines), `dbt-core` (transforming data in a warehouse with  
  SQL), `pyspark` (processing very large data on many computers), `duckdb`  
  (fast SQL directly on CSV and Parquet files), `pyarrow` (the Parquet file  
  format), `pandera` (checking data quality rules).  
- **AI data engineer:** `langchain`, `llama-index` (building RAG  
  applications), vector databases such as `pgvector` or Chroma.  

You may also meet `luigi`, an older pipeline tool, and `requests`, an older  
and very popular alternative to `httpx`.  

> **Tip:** learn the core first. `pandas`, `NumPy`, `matplotlib`, and SQL  
> cover most day-to-day data analysis. After that, add libraries based on the  
> role you are aiming for.  

## How this course is organised  

Before you start, check the [prerequisites](opt/predpoklady.md). The course  
expects that you can already write simple Python programs with variables,  
loops, functions, lists, and dictionaries.  

The chapters follow this order:  

1. **Python tools and basics for data work:** VS Code, Jupyter, `pip`,  
   [Decimal](decimal.md), and optionally [functions](opt/functions.md),  
   [command-line arguments](opt/cli-args.md), and [rich](opt/rich.md).  
2. **NumPy:** [arrays and basic operations](numpy.md).  
3. **Data sources:** [CSV, JSON, XML, and other formats](transforms.md),  
   [Excel files](openpyxl.md).  
4. **Charts:** [Matplotlib and Plotly](charts/README.md).  
5. **Web scraping:** [httpx](web-scrape/httpx.md) and  
   [selectolax](web-scrape/selectolax.md).  
6. **Databases:** [SQL basics](sql.md), [joins](sql-joins.md),  
   [relations](sql-relations.md), and [psycopg](psycopg.md).  
7. **Pandas:** [DataFrames, selections, sorting, and grouping](pandas/README.md),  
   then [cleaning data](clean-data.md).  
8. **Stocks and crypto:** [yfinance](yfinance.md), [ccxt](ccxt.md), and  
   [Binance](binance.md).  

## Glossary (slovník)  

| Term | Slovak | Meaning |  
|---|---|---|  
| data analysis | dátová analýza | Turning data into answers that support decisions |  
| data analyst | dátový analytik | Explains what happened and why, with reports and dashboards |  
| data engineer | dátový inžinier | Builds the systems that move and store data |  
| data scientist | dátový vedec | Uses statistics, experiments, and machine learning |  
| AI data engineer | dátový inžinier pre AI | Prepares data for AI systems and measures their quality |  
| dataset | dátová množina | A collection of data, usually one table or file |  
| data cleaning | čistenie dát | Fixing errors, missing values, and duplicates |  
| dashboard | dashboard, prehľadový panel | One page with the most important charts and numbers |  
| SQL | SQL | The language for asking a database questions |  
| data pipeline | dátový tok, pipeline | Automated steps that move and change data |  
| ETL / ELT | ETL / ELT | Extract, Transform, Load: get data, change it, save it |  
| data warehouse | dátový sklad | A central database with cleaned data for reporting |  
| data lake | dátové jazero | Large storage for raw files in their original form |  
| GDPR | GDPR | The EU regulation that protects personal data |  
| anonymisation | anonymizácia | Removing details that identify a person |  
| churn | odchod zákazníkov | Customers who stop buying or cancel a service |  
| conversion | konverzia | The share of visitors who do something we want, such as buy |  
| A/B test | A/B test | An experiment comparing two versions on two groups |  
| prediction model | predikčný model | A program that learns from past data to estimate new values |  
| machine learning | strojové učenie | Methods that let computers learn patterns from data |  
| LLM | veľký jazykový model | A large language model, the core of modern AI chatbots |  
| embedding | embedding, vektorová reprezentácia | Numbers that describe the meaning of a text |  
| vector database | vektorová databáza | A database that finds texts with a similar meaning |  
| RAG | RAG | Find relevant documents first, then let an LLM answer from them |  
| chunk | časť, úsek | A small piece of a longer document |  
| evaluation | vyhodnotenie | Measuring how good the answers of a model are |  
| library | knižnica | Ready-made code that you import into your program |  
