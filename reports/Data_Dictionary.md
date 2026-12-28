# InsightIQ — Dataset & Data Dictionary

## 1. Dataset Overview

- **Dataset:** Global Superstore
- **Source:** Kaggle — Global Superstore Dataset (https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset)
- **Original file:** Global_Superstore2.csv
- **Cleaned file:** Global_Superstore_Cleaned.csv
- **Total records:** 51,290
- **Total columns:** 24
- **Date range:** January 2011 – December 2014
- **Product categories:** 3
- **Regions:** 13

## 2. Data Dictionary

| Column | Data Type (Cleaned) | Description |
|---|---|---|
| Row ID | Integer | Unique identifier for each record |
| Order ID | String | Identifier for a customer order |
| Order Date | DateTime | Date when the order was placed |
| Ship Date | DateTime | Date when the order was shipped |
| Ship Mode | String | Shipping method used |
| Customer ID | String | Customer identifier |
| Customer Name | String | Name of the customer |
| Segment | String | Customer business segment |
| City | String | Customer city |
| State | String | Customer state or province |
| Country | String | Customer country |
| Postal Code | Float | Postal code, with missing values |
| Market | String | Global market classification |
| Region | String | Geographical sales region |
| Product ID | String | Product identifier |
| Category | String | Main product category |
| Sub-Category | String | Detailed product classification |
| Product Name | String | Name of the product |
| Sales | Float | Sales revenue for the order line |
| Quantity | Integer | Number of units purchased |
| Discount | Float | Discount applied as a decimal proportion |
| Profit | Float | Profit or loss from the transaction |
| Shipping Cost | Float | Cost associated with shipping |
| Order Priority | String | Priority assigned to the order |

## 3. Product Categories

- Technology
- Furniture
- Office Supplies

## 4. Data Quality Observations

- No exact duplicate records were found.
- Postal Code contains 41,296 missing values (80.51%).
- All other columns contain no missing values.
- Order Date and Ship Date were converted into datetime format.
- Negative profit values were retained because they represent business losses.
- All 51,290 records were preserved after cleaning.

## 5. Dataset Suitability

The dataset contains historical sales, customer, product and geographical information, making it suitable for business intelligence, sales trend analysis, customer segmentation and future sales forecasting.

The Category, Region and Order Date fields directly support the three mandatory Week 1 dashboard visualizations.