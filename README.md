<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=30&duration=3000&pause=1000&color=F75C7E&center=true&vCenter=true&width=850&lines=Uber+Data+Engineering+Project;End-to-End+ETL+Pipeline;Python+%7C+Mage.ai+%7C+PostgreSQL;From+Raw+Data+to+Analytics" alt="Typing SVG" />

<br/>

<img src="https://img.shields.io/badge/Project-Data%20Engineering-blue?style=for-the-badge&logo=databricks&logoColor=white"/>
<img src="https://img.shields.io/badge/Pipeline-ETL-orange?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Database-PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge"/>

<br/><br/>

**An End-to-End Data Engineering Project Using Python, Mage.ai & PostgreSQL**

Transforming 100,000+ raw Uber trip records into a structured Star Schema and analytics-ready dataset.

<br/>

<img src="https://komarev.com/ghpvc/?username=HarshShigvan&label=Repository%20Views&color=blueviolet&style=flat" />

</div>

---

# 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Project Objectives](#-project-objectives)
- [Why Local Instead of Cloud?](#-why-local-instead-of-cloud)
- [Tech Stack](#-tech-stack)
- [Architecture](#-end-to-end-pipeline-architecture)
- [ETL Pipeline](#-etl-pipeline-workflow)
- [Data Modeling](#-data-modeling--star-schema)
- [Database & Analytics](#-database--analytics-layer)
- [Project Results](#-project-results)
- [Problems & Solutions](#-problems-faced--solutions)
- [Project Structure](#-project-structure)
- [Screenshots](#-project-visualizations)
- [Future Improvements](#-future-improvements)
- [Key Learnings](#-key-learnings)

---

# 🚀 Project Overview

The **Uber Data Engineering End-to-End ETL Pipeline** demonstrates how raw transportation data can be transformed into a structured and analytics-ready database.

The project uses Python, Pandas, Mage.ai, SQLAlchemy, and PostgreSQL to build a complete ETL workflow.

Starting with a raw CSV dataset containing **100,000 records and 19 columns**, the pipeline extracts, cleans, transforms, and loads the data into a dimensional data model.

The final output is a PostgreSQL analytics table named `tbl_analytics`, created by joining the fact table with seven dimension tables.

### 📊 Dataset Information

| Attribute | Details |
|---|---|
| Dataset | `uber_data.csv` |
| Total Records | 100,000 |
| Total Columns | 19 |
| Source Format | CSV |
| Processing Library | Pandas |
| Database | PostgreSQL |
| Data Model | Star Schema |
| Dimension Tables | 7 |
| Fact Tables | 1 |
| Final Analytics Table | `tbl_analytics` |
| Final Records | 100,000 |

---

# 🎯 Project Objectives

- Build an end-to-end ETL pipeline.
- Extract raw Uber trip data from CSV files.
- Clean and transform data using Python and Pandas.
- Convert flat data into a Star Schema.
- Create seven dimension tables and one fact table.
- Automate pipeline execution using Mage.ai.
- Load transformed data into PostgreSQL.
- Perform SQL JOIN operations across dimensional tables.
- Create a final analytics-ready table.

---

# ☁️ Why Local Instead of Cloud?

Initially, the project was planned using Google Cloud Platform (GCP).

However, the GCP billing account (`My Billing Account 1`) was closed, preventing the use of services such as BigQuery, Cloud Storage, and Compute Engine.

Instead of depending on cloud services or risking unexpected billing charges, I decided to build the complete pipeline using a **100% free local environment**.

### 🖥️ Local Architecture

| Component | Local Solution |
|---|---|
| ETL Orchestration | Mage.ai |
| Data Processing | Python + Pandas |
| Database | PostgreSQL |
| Database Management | pgAdmin 4 |
| Database Connection | SQLAlchemy |
| Data Modeling | Star Schema |

Although the infrastructure is local, the core data engineering concepts remain applicable to cloud-based architectures.

---

# 🛠️ Tech Stack

<div align="center">

### Programming & Data Processing

<img src="https://skillicons.dev/icons?i=python,postgres,git,github" />

<br/><br/>

### Technologies

<img src="https://img.shields.io/badge/Pandas-Data%20Manipulation-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/SQLAlchemy-Database%20Connection-D71F00?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Mage.ai-ETL%20Orchestration-7B61FF?style=for-the-badge"/>
<img src="https://img.shields.io/badge/pgAdmin-Database%20Management-326690?style=for-the-badge"/>

</div>

| Technology | Purpose |
|---|---|
| Python 3.11.9 | Programming and ETL logic |
| Pandas | Data cleaning and transformation |
| Mage.ai 0.9.81 | ETL pipeline orchestration |
| SQLAlchemy | Python-to-PostgreSQL connection |
| PostgreSQL | Relational database |
| pgAdmin 4 | Database management |
| Draw.io | Star Schema ER diagram |

---

# 🔄 End-to-End Pipeline Architecture

```mermaid
flowchart TD
    A["📁 Raw Uber CSV Dataset<br/>100,000 Rows × 19 Columns"]
    B["📥 EXTRACT<br/>Python + Pandas"]
    C["⚙️ TRANSFORM<br/>Data Cleaning & Processing"]
    D["⭐ STAR SCHEMA<br/>7 Dimension Tables + 1 Fact Table"]
    E["📤 LOAD<br/>SQLAlchemy"]
    F[("🐘 PostgreSQL<br/>uber_data_db")]
    G["🔗 SQL JOIN Operations<br/>7 Dimension Tables"]
    H[("📊 tbl_analytics<br/>100,000 Records")]
    I["📈 Future BI Dashboard<br/>Power BI / Tableau"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H -.-> I
```

### Pipeline Execution Flow

| Stage | Description | Output |
|---|---|---|
| Extract | Read raw CSV using Pandas | Raw DataFrame |
| Transform | Clean, process and model data | 8 structured tables |
| Load | Export tables using SQLAlchemy | PostgreSQL database |
| Analytics | Execute SQL JOIN operations | `tbl_analytics` |

---

# ⚙️ ETL Pipeline Workflow

## 1. Extract — Data Extraction

**File:** `load_uber_data.py`

The first stage reads the raw Uber dataset using Pandas.

Dataset location:

`E:/Desktop/de_uber_project/uber_data.csv`

Operations performed:

- Read CSV using `pd.read_csv()`.
- Load the dataset into a Pandas DataFrame.
- Verify dataset dimensions.
- Validate successful data extraction.

```text
Dataset: uber_data.csv

Rows:    100,000
Columns: 19

Tests:   1/1 passed
Status:  Successfully Loaded
```

## 2. Transform — Data Transformation

**File:** `transform_uber_data.py`

This stage converts raw flat data into a structured Star Schema.

### Data Cleaning

- Converted pickup datetime into proper datetime format.
- Converted dropoff datetime into proper datetime format.
- Removed duplicate records.
- Assigned a unique `trip_id`.
- Extracted relevant date and time attributes.
- Mapped numeric codes into readable descriptions.

### Dimension Tables

| Dimension Table | Description |
|---|---|
| `datetime_dim` | Pickup and dropoff date/time attributes |
| `passenger_count_dim` | Passenger count information |
| `trip_distance_dim` | Trip distance information |
| `rate_code_dim` | Rate code descriptions |
| `pickup_location_dim` | Pickup latitude and longitude |
| `dropoff_location_dim` | Dropoff latitude and longitude |
| `payment_type_dim` | Payment type descriptions |

### Fact Table

The `fact_table` contains:

- Trip ID
- Datetime dimension ID
- Passenger count dimension ID
- Trip distance dimension ID
- Rate code dimension ID
- Pickup location dimension ID
- Dropoff location dimension ID
- Payment type dimension ID
- Fare amount
- Extra charges
- MTA tax
- Tip amount
- Tolls amount
- Improvement surcharge
- Total amount

```text
Transformation: Successful

Dimension Tables: 7
Fact Tables:      1
Total Tables:     8

Tests: 1/1 passed
```

## 3. Load — Data Loading

**File:** `export_to_postgres.py`

The transformed data was loaded into a local PostgreSQL database using SQLAlchemy.

### Database Configuration

```text
Database Name: uber_data_db
Database:      PostgreSQL
Management:    pgAdmin 4
Connection:    SQLAlchemy
```

### Loading Process

1. Created a SQLAlchemy database engine.
2. Established a connection with PostgreSQL.
3. Iterated through all eight DataFrames.
4. Loaded each DataFrame into its respective SQL table.
5. Used `if_exists="replace"` to replace existing tables during execution.

### Loading Result

| Table Category | Number of Tables | Rows Per Table |
|---|---:|---:|
| Dimension Tables | 7 | 100,000 |
| Fact Table | 1 | 100,000 |
| **Total** | **8** | **100,000 each** |

---

# ⭐ Data Modeling — Star Schema

The raw dataset originally contained flat, denormalized data.

To make the data more structured and suitable for analytical queries, I implemented a **Star Schema**.

### Star Schema Components

- One central Fact Table.
- Seven Dimension Tables.
- Dimension IDs connecting the fact table to descriptive information.
- Measures stored in the fact table.

<div align="center">

<img src="images/uber_data_model.drawio.png" width="95%" alt="Uber Star Schema ER Diagram"/>

**Figure: Uber Data Warehouse Star Schema**

</div>

### Schema Structure

```mermaid
flowchart TB
    F["⭐ FACT TABLE"]

    D1["datetime_dim"]
    D2["passenger_count_dim"]
    D3["trip_distance_dim"]
    D4["rate_code_dim"]
    D5["pickup_location_dim"]
    D6["dropoff_location_dim"]
    D7["payment_type_dim"]

    D1 --> F
    D2 --> F
    D3 --> F
    D4 --> F
    D5 --> F
    D6 --> F
    D7 --> F
```

---

# 🐘 Database & Analytics Layer

After loading all eight tables into PostgreSQL, the next step was to create an analytics-ready table.

**File:** `analytics_query.sql`

### SQL Operations

- Seven JOIN operations.
- Fact and dimension table integration.
- Selection of relevant analytical columns.
- Creation of the final `tbl_analytics` table.

### PostgreSQL Query Structure

```sql
DROP TABLE IF EXISTS tbl_analytics;

CREATE TABLE tbl_analytics AS

SELECT
    -- Fact table columns
    -- Datetime dimension columns
    -- Passenger dimension columns
    -- Trip distance dimension columns
    -- Rate code dimension columns
    -- Pickup location columns
    -- Dropoff location columns
    -- Payment type columns

FROM fact_table f

JOIN datetime_dim dt
    ON f.datetime_id = dt.datetime_id

-- Additional dimension JOIN operations
-- for the remaining six dimension tables
;
```

*Refer to `analytics_query.sql` for the complete executable SQL.*

### Final Analytics Table

```text
Table Name: tbl_analytics
Database: uber_data_db
Total Records: 100,000
Execution Time: 1.594 seconds
Status: Successfully Created
```

---

# 📊 Project Results

<div align="center">

<img src="https://img.shields.io/badge/Raw%20Records-100,000-blue?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Raw%20Columns-19-orange?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Dimension%20Tables-7-purple?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Fact%20Tables-1-green?style=for-the-badge"/>

<br/><br/>

<img src="https://img.shields.io/badge/Final%20Records-100,000-success?style=for-the-badge"/>
<img src="https://img.shields.io/badge/SQL%20JOINs-7-blue?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Query%20Time-1.594%20sec-informational?style=for-the-badge"/>

</div>

### Achievement Summary

| Metric | Result |
|---|---|
| Raw Dataset | 100,000 × 19 |
| Extraction | Successful |
| Transformation | Successful |
| Dimension Tables | 7 |
| Fact Tables | 1 |
| PostgreSQL Loading | Successful |
| SQL JOIN Operations | 7 |
| Final Analytics Records | 100,000 |
| Final Query Execution | 1.594 seconds |

---

# 🐛 Problems Faced & Solutions

### Problem 1: Python Unicode Escape Error

**Error:**

```text
SyntaxError: (unicode error)
'unicodeescape' codec can't decode bytes
```

**Cause:**

The Windows project path contained `\u` in `\uber_etl_project`, which Python interpreted as a Unicode escape sequence.

**Solution:**

- Stopped the running Mage.ai server.
- Renamed the project folder from `uber_etl_project` to `de_etl_project`.
- Replaced Windows backslashes with forward slashes in file paths.
- Restarted Mage.ai.

```python
"E:/Desktop/de_uber_project/uber_data.csv"
```

**Result:** Error successfully resolved.

### Problem 2: Python Line Continuation Error

**Error:**

```text
SyntaxError: unexpected character
after line continuation character
```

**Cause:**

An incorrect double backslash was used while writing the DataFrame merge operations.

**Solution:**

Removed unnecessary line continuation backslashes and wrapped the complete `df.merge()` chain inside parentheses.

**Result:** Transformation code executed successfully.

### Problem 3: PostgreSQL SQL Syntax Error

**Error:**

```text
ERROR: syntax error at or near "TABLE"
```

**Cause:**

The original query used BigQuery syntax:

```sql
CREATE OR REPLACE TABLE tbl_analytics AS
```

PostgreSQL does not support this syntax.

**Solution:**

Replaced it with PostgreSQL-compatible syntax:

```sql
DROP TABLE IF EXISTS tbl_analytics;

CREATE TABLE tbl_analytics AS
SELECT ...
```

**Result:** Query executed successfully and created the final table containing 100,000 records.

### Problem 4: Database Password Security

**Problem:**

The PostgreSQL password was hardcoded in the local Python database connection script.

**Solution:**

Before uploading the project to GitHub:

- Removed the actual database password.
- Replaced it with a placeholder.

```python
YOUR_PASSWORD
```

**Result:** Actual database credentials were not exposed in the public repository.

---

# 📂 Project Structure

```text
Uber-Data-Engineering-Project/
│
├── images/
│   ├── er_diagram.png
│   ├── mage_pipeline.png
│   └── pgadmin_analytics.png
│
├── load_uber_data.py
├── transform_uber_data.py
├── export_to_postgres.py
├── analytics_query.sql
├── uber_data.csv
└── README.md
```

### Important Files

| File | Description |
|---|---|
| `load_uber_data.py` | Extracts raw CSV data |
| `transform_uber_data.py` | Cleans and transforms data into Star Schema |
| `export_to_postgres.py` | Loads transformed tables into PostgreSQL |
| `analytics_query.sql` | Creates the final analytics table |
| `er_diagram.png` | Star Schema ER diagram |
| `mage_pipeline.png` | Mage.ai pipeline execution screenshot |
| `pgadmin_analytics.png` | PostgreSQL tables and analytics output |

---

# 🖼️ Project Visualizations

### 1. Mage.ai ETL Pipeline

<div align="center">

<img src="images/Screenshot 2026-12-21 014251.png" width="95%" alt="Mage.ai ETL Pipeline"/>

**Mage.ai Pipeline Execution**

</div>

### 2. Star Schema ER Diagram

<div align="center">

<img src="images/uber_data_model.drawio.png" width="95%" alt="Star Schema"/>

**Database Relationship Diagram**

</div>

### 3. PostgreSQL Analytics Output

<div align="center">

<img src="images/Screenshot 2026-12-21 014607.png" width="95%" alt="PostgreSQL Analytics Output"/>

**PostgreSQL Database and Final Analytics Table**

</div>

---

# 🔮 Future Improvements

### 1. Business Intelligence Dashboard

Connect PostgreSQL's `tbl_analytics` table to Power BI or Tableau.

Potential dashboard insights:

- Revenue by Payment Type.
- Peak Pickup Hours.
- Average Trip Distance.
- Passenger Count Analysis.
- Tip Amount Analysis.
- Trip Distribution by Rate Code.

### 2. Cloud Migration

Once cloud billing access becomes available, migrate the existing architecture to cloud infrastructure.

Potential technologies:

- Google Cloud Storage.
- Google BigQuery.
- AWS S3.
- AWS RDS.

### 3. Pipeline Improvements

- Implement incremental data loading.
- Add automated data quality checks.
- Introduce logging and error monitoring.
- Implement scheduled pipeline execution.
- Explore Apache Airflow for orchestration.

---

# 📚 Key Learnings

Through this project, I gained practical experience with:

- Understanding the complete ETL lifecycle.
- Extracting data from CSV files using Python.
- Cleaning and transforming datasets using Pandas.
- Building dimensional data models.
- Understanding Fact and Dimension tables.
- Implementing Star Schema architecture.
- Orchestrating ETL workflows using Mage.ai.
- Connecting Python applications to PostgreSQL using SQLAlchemy.
- Loading multiple DataFrames into relational database tables.
- Writing SQL JOIN queries.
- Creating analytics-ready datasets.
- Debugging Python and SQL errors.
- Managing database credentials before publishing code to GitHub.

---

# 👨‍💻 Author

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=23&pause=1000&color=36BCF7&center=true&vCenter=true&width=500&lines=Harsh+Shigvan;Aspiring+Data+Engineer;Learning+by+Building+Projects" />

<br/>

**Harsh Shigvan**

Computer Science & Engineering Student

<br/>

<a href="https://github.com/HarshShigvan">
<img src="https://img.shields.io/badge/GitHub-HarshShigvan-181717?style=for-the-badge&logo=github"/>
</a>

<br/><br/>

⭐ If you find this project useful, consider giving it a star!

**Built with curiosity, consistency, and a passion for Data Engineering.**

</div>
