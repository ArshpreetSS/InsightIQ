# Data assets

InsightIQ uses the [Global Superstore dataset on Kaggle](https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset).

| File | Purpose |
|---|---|
| `Global_Superstore2.csv` | Source Global Superstore sales data (51,290 rows, 24 fields). |
| `../notebooks/Global_Superstore_Cleaned.csv` | Dataset exported by the analysis notebook, used for visualization. |
| `data.csv` | Legacy additional CSV present in the repository; **not needed** by the current analysis notebook. |

The source CSV is read with `encoding="cp1252"`. The notebook preserves rows with missing postal codes and retains negative profits. Dates are interpreted with `dayfirst=True`.

**Data handling:** Confirm the original dataset's license and redistribution conditions before distributing these files or Power BI files that embed the data. The availability of a dataset on Kaggle is not itself permission to redistribute it.

**Note:** `data.csv` is a substantial legacy file (approximately 45 MB). Review and remove it from version control only if you are certain it is not needed.
