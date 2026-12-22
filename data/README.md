# Practice data

A small, fictional retail dataset. All names and orders are generated; no real customer data is used.

| File | Contents |
|---|---|
| `retail/customers.csv` | 60 customers |
| `retail/products.csv` | 12 products |
| `retail/orders_2026_10.csv` | October orders |
| `retail/orders_2026_11.csv` | November orders |

The order files contain deliberate problems: duplicates, missing customers, invalid quantities, an unknown product, late-arriving orders, changed statuses, and an extra column in November.

To recreate the files, run `python data/generate_sample_data.py`.
