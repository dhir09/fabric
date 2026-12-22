# Lab: Medallion Lakehouse

Build a lakehouse from raw CSV files to a star schema.

| Notebook | Result |
|---|---|
| `01_bronze.ipynb` | Raw files loaded into tables without changes |
| `02_silver.ipynb` | One clean row per order, with invalid rows kept separately |
| `03_gold.ipynb` | `fact_sales`, `dim_customer`, `dim_product`, `dim_date` |

## Set up

1. Download this repository from GitHub: **Code**, then **Download ZIP**, and extract it.
2. In your Fabric workspace, create a lakehouse named `retail_lakehouse`.
3. Import the three notebooks into the workspace.
4. Open each notebook and add `retail_lakehouse` as its default lakehouse.

The first notebook copies the data from GitHub, so there is nothing to upload.

## First run: October

Run the notebooks in order and compare your results.

| Check | Expected |
|---|---|
| Rows in `bronze_orders` | 308 |
| Rows in `silver_orders` | 296 |
| Rows in `silver_orders_rejected` | 4 |
| Completed sales, October | 1,308,489 |

## Second run: add November

In `01_bronze`, change the `ORDER_FILES` line to:

```python
ORDER_FILES = ["orders_2026_10.csv", "orders_2026_11.csv"]
```

Run all three notebooks again.

| Check | Expected |
|---|---|
| Rows in `bronze_orders` | 645 |
| Rows in `silver_orders` | 603 |
| Rows in `silver_orders_rejected` | 9 |
| Completed sales, October | 1,525,379 |
| Completed sales, November | 1,540,604 |

Run them a third time. The numbers should not change.

## Exercises

1. October sales increased after the November file was loaded. Find the two reasons.
2. How many orders have no customer, and how does the gold layer handle them?
3. Which column appears only in the November file, and what value do October orders have in it?
4. Add a gold table showing completed sales by city and category.
5. Run the three notebooks in order from a data pipeline.
