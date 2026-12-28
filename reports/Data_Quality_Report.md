# InsightIQ — Data Quality Report

## 1. Initial Dataset Inspection

| Metric | Result |
|---|---:|
| Total records | 51,290 |
| Total columns | 24 |
| Memory usage | 9.4 MB |
| Exact duplicate rows | 0 |
| Missing postal codes | 41,296 |
| Missing postal code percentage | 80.51% |
| Date range | 2011–2014 |
| Product categories | 3 |
| Regions | 13 |

## 2. Python Functions Used

| Function | Purpose |
|---|---|
| pd.read_csv() | Load the CSV dataset |
| df.head() | Preview the dataset |
| df.shape | Identify dataset dimensions |
| df.info() | Inspect data types and non-null counts |
| df.describe() | Generate summary statistics |
| df.isnull().sum() | Count missing values |
| df.duplicated().sum() | Identify duplicate records |
| df.nunique() | Count distinct values |
| pd.to_datetime() | Convert strings into dates |
| df.drop_duplicates() | Remove exact duplicate records |
| df.to_csv() | Export the cleaned dataset |

## 3. Statistical Summary

| Metric | Mean | Minimum | Maximum |
|---|---:|---:|---:|
| Sales | 246.49 | 0.44 | 22,638.48 |
| Quantity | 3.48 | 1 | 14 |
| Discount | 14.29% | 0% | 85% |
| Profit | 28.61 | -6,599.98 | 8,399.98 |
| Shipping Cost | 26.38 | 0 | 933.57 |

## 4. Data Cleaning Operations

- Resolved CSV character encoding issues using Windows-1252 encoding.
- Converted Order Date and Ship Date into datetime format using day-first parsing.
- Removed unnecessary whitespace from text columns.
- Applied exact duplicate removal.
- Retained missing postal codes to prevent unnecessary data loss.
- Preserved negative profit values because they represent business losses.
- Exported the cleaned dataset for Power BI.

## 5. Cleaning Results

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Records | 51,290 | 51,290 |
| Columns | 24 | 24 |
| Exact duplicates | 0 | 0 |
| Missing postal codes | 41,296 | 41,296 |

## 6. Key Business Observations

- Total sales reached approximately 12.64 million.
- Total profit reached approximately 1.47 million.
- The dataset contains 1,590 distinct customer IDs.
- Average order value is approximately 504.99.
- Technology generates the highest sales among product categories.
- Central is the highest-performing region by sales.
- Monthly sales demonstrate an overall upward trend between 2011 and 2014.

## 7. Conclusion

The dataset was inspected and prepared for business intelligence analysis using Python and Pandas. All 51,290 records were preserved, and the cleaned dataset was successfully imported into Power BI to create an interactive sales analytics dashboard.

Missing postal codes remain a documented limitation. Country, Market and Region are used for geographical analysis instead.