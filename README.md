# InsightIQ

<div align="center">

### BUSINESS INTELLIGENCE & SALES ANALYTICS PLATFORM

**From raw retail transactions to actionable business insights.**

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)

![Project](https://img.shields.io/badge/Project-InsightIQ-14B8A6)
![Records](https://img.shields.io/badge/Records-51%2C290-17263A)
![Internship](https://img.shields.io/badge/ReadyNest-Winter%202026--27-64748B)

[**Live Streamlit Dashboard**](https://insightiq-gg.streamlit.app/) · [**Analysis Notebook**](notebooks/InsightIQ_Analysis.ipynb) · [**Dataset**](https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset) · [**GitHub Repository**](https://github.com/ArshpreetSS/InsightIQ)

</div>

---

## 01 — Overview

**InsightIQ** is a business intelligence and sales analytics project developed for the **ReadyNest Corp Winter Internship 2026–27**. It uses Python, Pandas, and Microsoft Power BI to explore historical retail transactions, prepare reliable data, and communicate performance through an interactive dashboard.

The analysis focuses on five business questions:

1. How much sales revenue and profit did the business generate?
2. How did monthly sales change from 2011 to 2014?
3. Which product categories contributed the most sales?
4. Which regions performed best?
5. How many orders and customers contributed to the results?

## 02 — Performance Snapshot

| KPI | Result |
|:---|---:|
| **Total sales** | **12.64M** |
| **Total profit** | **1.47M** |
| **Unique customers** | **1,590** |
| **Total orders** | **~25K** |
| **Average order value** | **504.99** |
| Dataset records | 51,290 |
| Product categories | 3 |
| Sales regions | 13 |
| Analysis period | 2011–2014 |

> Figures are rounded values from the project analysis and Power BI prototype. Monetary values are shown without a currency symbol pending confirmation of the dataset's reporting currency.

## 03 — Analytics Workflow

```mermaid
flowchart TD
    A["01 · DATA ACQUISITION<br/>Kaggle / Global Superstore"]
    B["02 · DATA INGESTION<br/>Python / Pandas / Jupyter"]
    C["03 · DATA QUALITY ASSESSMENT<br/>Types / Missing Values / Duplicates"]
    D["04 · DATA PREPROCESSING<br/>Date Conversion / Text Cleaning"]
    E["05 · CLEAN DATASET<br/>51,290 Preserved Records"]
    F["06 · BUSINESS INTELLIGENCE<br/>Power BI / DAX Measures"]

    A --> B --> C --> D --> E --> F

    F --> G["Sales Trends"]
    F --> H["Product Categories"]
    F --> I["Regional Performance"]
    F --> J["Business KPIs"]

    G --> K["07 · ACTIONABLE INSIGHTS"]
    H --> K
    I --> K
    J --> K

    classDef process fill:#17263a,stroke:#2dd4bf,color:#ffffff
    classDef analysis fill:#25354b,stroke:#94a3b8,color:#ffffff
    classDef outcome fill:#0f3c3e,stroke:#2dd4bf,color:#ffffff
    class A,B,C,D,E,F process
    class G,H,I,J analysis
    class K outcome
```

## 04 — Power BI Dashboard

The current Power BI prototype includes:

- **KPI cards:** Total Sales, Total Profit, Total Orders, Total Customers, and Average Order Value.
- **Sales trend:** Monthly performance across the 2011–2014 reporting period.
- **Category comparison:** Technology, Furniture, and Office Supplies.
- **Regional comparison:** Sales across 13 geographical regions.
- **Interactive slicers:** Category, Region, and Year.

![InsightIQ Dashboard](screenshots/Dashboard.png)

## 05 — Data Source

| Property | Value |
|:---|:---|
| Dataset | Global Superstore |
| Source | [Kaggle — Global Superstore](https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset) |
| Original file | `data/Global_Superstore2.csv` |
| Cleaned file | `notebooks/Global_Superstore_Cleaned.csv` |
| Observations | 51,290 |
| Fields | 24 |
| Time period | January 2011 – December 2014 |
| Original CSV encoding | Windows-1252 (`cp1252`) |

The data includes orders, customers, products, sales, profit, shipping cost, discounts, and geographical attributes.

## 06 — Data Quality & Preparation

| Check | Finding |
|:---|---:|
| Exact duplicate rows | **0** |
| Missing postal codes | **41,296** |
| Postal code missing rate | **80.51%** |
| Other missing fields | **0** |
| Records retained | **51,290 (100%)** |

**Processing decisions**

- Read the source file using `cp1252` encoding.
- Convert order and shipping dates using day-first parsing.
- Remove unnecessary whitespace in text fields.
- Check for duplicate transactions and descriptive outliers.
- Preserve negative profit values because they represent meaningful losses.
- Keep missing postal codes rather than deleting most of the dataset.
- Export the cleaned CSV for downstream Power BI analysis.

## 07 — Key Findings

**Technology leads category sales.** Technology contributes the highest sales among the three product categories.

**Central leads regional sales.** The Central region records the largest sales total; Canada records the lowest among the displayed regions.

**Sales generally increased across the historical period.** The monthly time series shows an overall upward trend from 2011 through 2014, with intermittent fluctuations.

**Negative-profit transactions warrant investigation.** Loss-making transactions can be studied further using discount, product, and shipping fields.

## 08 — Technology Stack

| Tool | Use |
|:---|:---|
| **Python** | Data processing and analysis |
| **Pandas** | Data inspection, cleaning, and aggregation |
| **NumPy** | Numerical calculations |
| **Jupyter Notebook** | Reproducible analysis |
| **KaggleHub** | Dataset download |
| **Power BI** | Interactive business dashboard |
| **Streamlit** | Interactive browser dashboard |
| **Plotly** | Interactive visualizations |
| **DAX** | Measures and performance indicators |
| **VS Code** | Local development |
| **Git / GitHub** | Version control and project documentation |

## 09 — Repository Layout

```text
InsightIQ/
├── data/
│   ├── Global_Superstore2.csv
│   ├── advanced_eda/
│   └── README.md
├── notebooks/
│   ├── InsightIQ_Analysis.ipynb
│   ├── 02_Advanced_EDA.ipynb
│   └── Global_Superstore_Cleaned.csv
├── powerbi/
│   └── InsightIQ_Dashboard.pbix
├── reports/
│   ├── Project_Planning.md
│   ├── Business_Insights.md
│   ├── Data_Dictionary.md
│   └── Data_Quality_Report.md
├── screenshots/
│   └── Dashboard.png
├── .streamlit/
│   └── config.toml
├── app.py
├── .gitignore
├── requirements.txt
└── README.md
```

*The repository also contains empty `.gitkeep` placeholders in some directories.*

## 10 — Getting Started

### Clone

```bash
git clone https://github.com/ArshpreetSS/InsightIQ.git
cd InsightIQ
```

### Set up Python

```bash
python -m venv .venv
```

On Windows PowerShell, activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

### Run the analysis

Open [`notebooks/InsightIQ_Analysis.ipynb`](notebooks/InsightIQ_Analysis.ipynb) in VS Code or Jupyter.

The notebook uses relative dataset paths for loading the original CSV. The output path remains relative to Jupyter's current working directory; if rerunning from the project root, adjust the export location accordingly.

Example dataset-loading code:

```python
import pandas as pd
from pathlib import Path

dataset_path = Path("../data/Global_Superstore2.csv")
df = pd.read_csv(dataset_path, encoding="cp1252", low_memory=False)
```

The included `notebooks/Global_Superstore_Cleaned.csv` is the processed dataset for the dashboard.

### Reproduce Phase 1 advanced EDA

Open the [advanced EDA notebook](notebooks/02_Advanced_EDA.ipynb) in JupyterLab or VS Code and run all cells in order. It reads the included cleaned CSV and regenerates the [business insights report](reports/Business_Insights.md) and [ten Power BI summary tables](data/advanced_eda/). To run it from the repository root in a terminal, use the following command.

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/02_Advanced_EDA.ipynb
```

In Power BI Desktop, use **Get data → Text/CSV** to import each summary you need. The monthly and yearly files contain period totals and growth. Seasonality has one row per calendar month. Category, subcategory, region, segment and discount band each summarize the full dataset independently. Product rankings contain ten rows per ranking, and correlations contain one coefficient per measure pair.

Set `Month` to Date and format `Margin`, `MoM`, `YoY` and `MeanAnnualShare` as percentages. Blank growth values indicate an unavailable comparison period. Sort `MonthName` by `MonthNumber` and `DiscountBand` by `BandOrder`. To roll up margins within one summary, divide summed profit by summed sales. Adding sales across summary files would count the same transactions multiple times.

### Run the Streamlit dashboard

```bash
python -m streamlit run app.py
```

The monthly sales chart includes a six-month forecast for the selected category and region. Selecting a year sets the forecast cutoff to the end of that year. Each projection uses the same month of the previous year, scaled by the growth between the last two 12-month totals when available. With only one year of history, it repeats the previous year's monthly sales. The KPI cards and category and region charts summarize observed transactions.

Streamlit opens an interactive local dashboard with year, region, and category filters. The app uses the checked-in cleaned CSV; no API keys or cloud database are required. **Live app:** [insightiq-gg.streamlit.app](https://insightiq-gg.streamlit.app/).

The dotted historical forecast repeats the calculation in consecutive six-month blocks, starting after two years of training data. Each block uses only earlier sales. The reported error divides the sum of absolute monthly errors by total observed sales in the backtest. Once twelve backtested months are available, the shaded range extends one historical error allowance above and below each future estimate, with a floor of zero. The allowance is the 90th percentile of absolute monthly backtest errors. Future coverage can vary.

## 11 — Documentation

| Resource | Purpose |
|:---|:---|
| [Analysis notebook](notebooks/InsightIQ_Analysis.ipynb) | Python inspection and cleaning |
| [Project planning](reports/Project_Planning.md) | Business goals, questions, KPIs and timeline |
| [Data dictionary](reports/Data_Dictionary.md) | Dataset fields and their meanings |
| [Source dataset](https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset) | Dataset provenance |

[Data quality report](reports/Data_Quality_Report.md) documents missing values, statistical checks, and cleaning outcomes.



## 12 — Limitations & Responsible Data Use

This project is a **historical, descriptive analysis**, not a live sales reporting system. Data covers 2011–2014 and does not represent current retail conditions. Missing postal codes limit postal-level analysis; the original dataset provenance and redistribution conditions should be verified before republishing.

## 13 — Developer

**Arshpreet Singh Saini**  
ReadyNest Corp · Winter Data Analytics Internship 2026–27

[GitHub Profile](https://github.com/ArshpreetSS) · [InsightIQ Repository](https://github.com/ArshpreetSS/InsightIQ)

---

<div align="center">

**INSIGHTIQ**

*DATA → ANALYSIS → INTELLIGENCE*

</div>
