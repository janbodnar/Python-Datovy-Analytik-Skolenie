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
- which Python libraries are most important.  

## Data analysis (dátová analýza)  

Data analysis is the process of collecting, cleaning, exploring, and  
interpreting data to answer questions and support decisions. A typical  
analysis follows these steps:  

1. **Ask a clear question.** What do we want to know? For example: "Why did  
   sales fall last month?"  
2. **Collect the data.** Find the relevant tables, files, APIs, or logs.  
3. **Clean and prepare the data.** Fix missing values, remove duplicates,  
   convert types, and join related datasets.  
4. **Explore and analyse.** Calculate summaries, compare groups, look for  
   trends, and test hypotheses.  
5. **Visualise and communicate.** Show the important results in clear charts  
   or a short report.  
6. **Support a decision.** The result should help someone decide or act. Good  
   analysis also says what the data cannot tell us.  

There are several common kinds of analysis:  

- **Descriptive analysis:** What happened? For example, monthly sales by  
  region.  
- **Diagnostic analysis:** Why did it happen? For example, which product or  
  customer group caused the drop?  
- **Predictive analysis:** What is likely to happen next? For example, a  
  forecast of next month's demand.  
- **Prescriptive analysis:** What should we do? For example, which price or  
  stock level gives the best result.  

Data analysis is not only making charts. It also means checking whether the  
data is trustworthy, documenting assumptions, and explaining results so that  
people without a technical background can understand them.  

## The main data roles at a glance  

| Role | Main question | Main focus |  
|---|---|---|  
| Data analyst | What happened, and why? | Reports, dashboards, business insights |  
| Data engineer | How do we move and store data reliably? | Pipelines, databases, infrastructure |  
| Data scientist | What will happen, or what should we test? | Statistics, experiments, machine learning |  
| AI data engineer | How do we give AI systems trustworthy data? | AI/LLM data pipelines, retrieval, quality and evaluation |  

The roles overlap. In a small company, one person may do several of them. In  
a large company, each role is usually a separate team that works closely with  
the others.  

### Data analyst (dátový analytik)  

A **data analyst** turns data into practical insight for business decisions.  
They help managers, product teams, and other colleagues understand what is  
happening and why.  

Typical tasks:  

- query databases with SQL to get the needed data,  
- clean, combine, and summarise data in spreadsheets or Python (`pandas`),  
- build reports and dashboards,  
- find trends, compare segments, and explain changes in key numbers,  
- present findings clearly to people who do not work with data every day.  

Important skills include curiosity, carefulness, SQL, basic statistics, data  
visualisation, clear communication, and Python with `pandas`. A data analyst  
often works with data that already exists in a data warehouse or reporting  
system.  

### Data engineer (dátový inžinier)  

A **data engineer** builds and maintains the systems that move and store data.  
Data analysts and data scientists need clean, complete, and up-to-date data;  
the data engineer makes sure it arrives reliably.  

Typical tasks:  

- build **ETL/ELT pipelines** (Extract, Transform, Load) that collect data from  
  different sources,  
- design databases, data warehouses, and data lakes,  
- connect APIs, files, applications, and event streams,  
- automate scheduled jobs and monitor failures,  
- protect data quality, security, access permissions, and performance.  

Important skills include SQL, Python, database systems, cloud platforms, data  
modelling, and tools such as Airflow, Luigi, Prefect, Dagster, dbt, or Spark.  
A data engineer thinks  
about reliability and scale: what happens when a source changes, a job fails,  
or the amount of data grows ten times larger?  

### Data scientist (dátový vedec)  

A **data scientist** uses statistics, experiments, and machine learning to  
answer questions about prediction, uncertainty, and complex patterns. They  
often work on questions such as "Which customers are likely to leave?" or  
"Does this new feature improve conversion?"  

Typical tasks:  

- turn a business problem into a statistical or machine-learning problem,  
- design and analyse experiments such as A/B tests,  
- build and validate predictive models (regression, classification,  
  clustering),  
- measure model quality and explain its limitations,  
- work with engineers to put a model into production.  

Important skills include probability and statistics, machine learning, Python  
(`pandas`, `NumPy`, `scikit-learn`), and domain knowledge. The difference from  
a data analyst is a matter of focus: an analyst mostly explains what happened  
and supports decisions with data, while a scientist often goes further into  
experimentation, prediction, and modelling. The titles can overlap in practice.  

### AI data engineer  

An **AI data engineer** is a newer, emerging role at the intersection of data  
engineering, machine learning, and AI applications. Modern AI systems, such as  
chatbots and large language models (LLMs), need more than clean tables. They  
also need documents, text, images, embeddings, search indexes, and evaluation  
data.  

Typical tasks:  

- build data pipelines for AI applications, especially for unstructured data  
  such as documents, emails, web pages, and support tickets,  
- prepare and clean training or fine-tuning datasets,  
- split documents into chunks and create **embeddings** stored in a vector  
  database (for example `pgvector`, Chroma, Pinecone, or Weaviate) for  
  **RAG** (Retrieval-Augmented Generation),  
- manage metadata, permissions, privacy, personal data, and data lineage,  
- keep data fresh and monitor the quality of inputs and outputs of AI systems,  
- build evaluation datasets and benchmarks, and version data pipelines and  
  models.  

An AI data engineer needs the same foundations as a data engineer (SQL,  
Python, pipelines, cloud, data quality) plus knowledge of LLM APIs, embeddings,  
vector search, RAG, and AI evaluation. Job descriptions for this role vary;  
you may also see titles such as *AI/ML data engineer* or *LLM data engineer*.  

A simple way to see the difference: a classic data engineer moves daily sales  
records into a data warehouse. An AI data engineer makes sure the company's  
product manuals, help pages, and policies are cleaned, indexed, protected,  
and up to date so that an AI assistant can find the right answer.  

## How the roles work together  

Imagine an online shop that wants to reduce customer churn and launch an AI  
support assistant:  

1. The **data engineer** builds a reliable pipeline from order, payment, and  
   inventory systems into the company's data warehouse.  
2. The **data analyst** creates a dashboard and finds that customers often  
   leave after a certain fee is added at checkout.  
3. The **data scientist** builds a churn prediction model and helps design an  
   A/B test for a new checkout flow.  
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

## Most important Python libraries  

No single library does everything. The table below lists the main libraries  
used in this course and in typical Python data work. Third-party libraries  
are installed with `pip`, for example:  

```bash  
pip install pandas numpy matplotlib  
```  

Some modules are part of the standard library and need no installation; they  
are marked as *(built-in)*.  

| Library | Category | What it is used for |  
|---|---|---|  
| `numpy` | Data analysis | Fast arrays, vectorised numerical math, and the foundation for `pandas`, plotting, and machine learning |  
| `pandas` | Data analysis | Tabular data in `DataFrame`s: reading files, cleaning, filtering, grouping, joining, and summarising |  
| `scipy` | Scientific computing | Advanced statistics, optimisation, numerical methods, and scientific calculations |  
| `decimal` (built-in) | Money and exact math | Exact decimal arithmetic and rounding rules for prices, invoices, and money |  
| `statistics` (built-in) | Statistics | Basic descriptive statistics: mean, median, spread, correlation, and simple regression |  
| `matplotlib` | Visualisation | The standard plotting library: line, bar, scatter, pie charts, and subplots |  
| `plotly` | Visualisation | Interactive charts that you can zoom, hover over, and embed in web apps |  
| `openpyxl` | Excel files | Reading and writing Excel `.xlsx` workbooks, formulas, and formatting |  
| `sqlalchemy` | Databases | SQL toolkit and ORM for working with databases from Python |  
| `psycopg` | Databases | PostgreSQL driver for Python (`psycopg2` is common in older projects) |  
| `sqlite3` (built-in) | Databases | A small local SQL database, useful for practice and simple applications |  
| `luigi` | Data engineering | Building batch data pipelines as tasks with dependencies and simple scheduling |  
| `apache-airflow` | Data engineering | Scheduling and monitoring data pipelines as DAGs, with retries and a web UI |  
| `prefect` / `dagster` | Data engineering | Modern Python workflow orchestration with observability and good local development support |  
| `dbt-core` | Data engineering | Transforming data in a warehouse with SQL models, tests, documentation, and lineage |  
| `pyspark` | Data engineering | Distributed big-data processing with Apache Spark |  
| `pyarrow` | Data engineering | Working with Parquet, columnar data, and fast data interchange between tools |  
| `duckdb` | Data engineering | In-process analytical SQL database for querying CSV, Parquet, and DataFrames |  
| `pandera` | Data engineering | Validating DataFrame schemas and data-quality rules in pipelines |  
| `httpx` / `requests` | Web and APIs | Sending HTTP requests and downloading data from APIs or web pages |  
| `selectolax` | Web scraping | Fast HTML/XML parsing for extracting text, links, and tables from web pages |  
| `streamlit` | Data apps | Turning Python scripts into interactive web dashboards and data applications |  
| `rich` | Terminal output | Coloured terminal text, tables, progress bars, and nicer command-line tools |  
| `jinja2` | Templates | Generating HTML pages, reports, and emails from templates |  
| `argparse` / `click` | Command-line tools | Writing scripts that accept command-line arguments and options |  
| `scikit-learn` | Machine learning | Classic machine-learning algorithms, train/test splitting, pipelines, and evaluation metrics |  
| `transformers` | AI and NLP | Pretrained transformer models for text classification, sentiment analysis, and other language tasks |  
| `ollama` | AI and LLMs | Running local large language models and vision models with a simple Python API |  
| `openai` | AI and LLMs | Calling OpenAI-compatible APIs for chat, embeddings, and other AI services |  
| `langchain` / `llama-index` | AI and RAG | Orchestrating LLM applications: loading documents, chunking, embeddings, and retrieval |  
| `yfinance` | Finance | Downloading stock and market data from Yahoo Finance |  
| `ccxt` | Cryptocurrency | Connecting to many crypto exchanges and downloading market data |  
| `faker` | Test data | Generating fake names, addresses, dates, and other realistic test data |  
| `tablib` | Data export | Exporting tabular datasets to CSV, JSON, Excel, and other formats |  
| `csv` / `json` (built-in) | Files | Reading and writing simple CSV and JSON files without extra libraries |  
| `datetime` (built-in) | Dates and times | Parsing, formatting, and calculating with dates and times |  

> **Tip:** learn the core first. `pandas`, `NumPy`, `matplotlib`, and SQL  
> cover most day-to-day data analysis. After that, add libraries based on the  
> role you are aiming for: databases and pipelines for data engineering,  
> `scikit-learn` and statistics for data science, or LLM APIs, vector search,  
> and evaluation tools for AI data engineering.  
