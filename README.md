# Infrastructure Telemetry Data Pipeline & Analytics

A Modern Data Stack (MDS) engineering project designed to ingest, process, and analyze server CPU telemetry data in real-time. This project implements a structured Medallion Architecture (Bronze, Silver, Gold layers) using Python and column-oriented Parquet files, optimized for ultra-fast analytical querying via DuckDB, and visualized through a high-performance Power BI NOC Dashboard.

---

## Architecture & Data Stack

The infrastructure processes high-velocity server logs through an optimized OLAP data pipeline:

* **Orchestration & Transformation:** Python 3 (Pandas)
* **Storage Layer:** Compressed Apache Parquet (Columnar Format)
* **Analytical Query Engine:** DuckDB (Vectorized SQL Engine)
* **Data Warehouse Modeling:** Dimensional Modeling (Star Schema)
* **Data Visualization:** Power BI Desktop

### Dimensional Model (Star Schema)

The Gold layer transforms the telemetry events into an enterprise-ready dimensional model designed for sub-second analytical dashboard rendering:

![Data Model](images/star_schema_model.png)

---

## Project Structure & Auto-Generated Folders

The project follows a modular, production-grade layout. 

```text
infrastructure-telemetry-pipeline/
├── dashboard/
│   └── infrastructure_noc_dashboard.pbix   # Power BI Dashboard file
├── data/                                   # Data Lakehouse (Git ignored)
│   ├── bronze/                             # Raw simulated log ingestion
│   ├── silver/                             # Cleaned and deduplicated telemetry
│   └── gold/                               # Final dimensional Parquet tables
├── images/                                 # Documentation assets and screenshots
├── scripts/
│   └── test_duckdb.py                      # Standalone SQL/DuckDB analytical tester
├── src/                                    # Pipeline core source code
│   ├── __pycache__/                        # Git ignored Python bytecode cache
│   ├── ingest.py                           # Data generation & simulation
│   ├── transform.py                        # Silver cleaning logic
│   └── load.py                             # Gold Star Schema modeling
├── .gitignore
├── main.py                                 # Main pipeline orchestrator
└── requirements.txt                        # Project dependencies

```

> ⚠️ **Important Note on Missing Folders:** To adhere to data engineering best practices, the local data stores inside the `data/` directory contain high-volume analytics files and are explicitly excluded via `.gitignore`. **You will not see the `data/` directory right after cloning the repository.** The orchestrator (`main.py`) is programmed to automatically detect, initialize, and generate this entire folder structure upon its first run.

---

## Script Directory & Execution Flow

Every component in this repository acts as a specific gear within the ETL (Extract, Transform, Load) micro-framework:

| Script / Directory | Core Responsibility | Execution Role |
| --- | --- | --- |
| `main.py` | Central Orchestrator | Execution entry point. Triggers and times the full end-to-end pipeline execution. |
| `src/ingest.py` | Data Ingestion (Bronze) | Simulates continuous telemetry streams from multiple active enterprise servers. |
| `src/transform.py` | Data Cleaning (Silver) | Processes raw data, enforces proper datatypes, drops anomalies, and calculates thresholds. |
| `src/load.py` | Star Schema Modeling (Gold) | Generates optimal dimension tables and logs operational facts into columnar `.parquet` storage. |
| `scripts/test_duckdb.py` | Standalone Ad-hoc Testing | Independent utility designed to query processed data using SQL without changing database states. |

---

## How to Adapt and Ingest Your Own Data

This pipeline is highly adaptable and can be easily modified to ingest your own real-world CSV or JSON infrastructure logs:

1. **Place Custom Data:** Disable the simulator in `src/ingest.py` and drop your custom logging files directly into the `data/bronze/` directory.
2. **Update the Schema Mapping:** Open `src/transform.py` and modify the Pandas cleansing schema mapping to match your custom column names (e.g., mapping your timestamps, hostname identifiers, or custom resource metrics).
3. **Adjust Gold Dimensions:** If your infrastructure logs include extra metadata (such as server IP addresses, operational regions, or application teams), you can add these columns directly into the `dim_servers` dictionary inside `src/load.py`.
4. **Run and Refresh:** Execute `main.py` to process your customized datasets straight into the Gold Parquet layer, making it instantly available for DuckDB and Power BI tracking.

---
## Configuring the Dashboard (Power BI)

The dashboard uses a `ProjectPath` parameter to locate the Parquet files in the Gold layer. Since Power BI Desktop cannot automatically detect the project's directory, this parameter must be set manually after cloning the repository:

1. Open `dashboard/infrastructure_noc_dashboard.pbix`
2. Go to **Home → Transform Data → Edit Parameters**
3. Under `ProjectPath`, replace the value with the path where you cloned the repository (e.g., `C:\Users\YourUser\projects\infrastructure-telemetry-pipeline`)
4. Click **Apply**, then **Refresh** to reload the data

---

## Setup & How to Run

Follow these instructions to spin up the pipeline and run the environment locally:

### 1. Clone the Repository & Install Dependencies

```bash
# Clone the project
git clone https://github.com/Lucas-Oliv2004/infrastructure-telemetry-pipeline.git
cd pipeline-telemetry-infra

# Install required packages
pip install -r requirements.txt

```

### 2. Execute the ETL Pipeline

Run the main orchestrator to automatically generate directories, simulate data streams, and build the Medallion layer architecture:

```bash
python main.py

```

---

## Data Validation & Analytical Queries (SQL)

To ensure strict data integrity inside the production-ready **Gold** layer and showcase the sub-second OLAP capabilities of **DuckDB**, a dedicated utility script can be used to query the underlying data lakehouse.

This script executes pure SQL queries natively and directly over compressed, binary `.parquet` files without needing to provision an expensive external SQL Server database.

### Running the SQL Validator

Execute the script from the root directory of the project:

```bash
python scripts/test_duckdb.py

```

### Analytical Output Example (CLI Preview)

![DuckDB CLI Preview](images/duckdb_cli_preview.png)

The vectorized database engine quickly aggregates high-volume infrastructure records into human-readable server metrics:

---

## Infrastructure NOC Dashboard

The optimized analytical datasets living inside the Gold layer directly fuel a professional, reactive Network Operations Center (NOC) monitoring panel designed in Power BI.

* **Instant Incident Identification:** Conditional rules-based card modules instantly visually alert operators to `CRITICAL` or `WARNING` resource states using industrial color coding.
* **Trend Analysis:** High-granularity line charts track historical server resource trajectories over time, mapping out peak consumption thresholds cleanly.

![NOC Dashboard](images/infrastructure_noc_dashboard.png)

---
