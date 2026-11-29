# Data Analytics Project

This repository contains the Week 1 exploratory data analysis and Week 2 data cleaning and SQLite database integration deliverables for the Product Inventory dataset.

## Repository Structure

```text
Data-Analytics-Project/
├── data_preprocessing/
│   ├── original_dataset.csv
│   ├── cleaned_dataset.csv
│   ├── data_exploration_week_1.ipynb
│   └── data_cleaning_week_2.ipynb
├── database/
│   └── project.db
├── README.md
└── requirements.txt
```

## Selected Columns (5 Columns)

| Column | Description | Reason for Selection |
|---|---|---|
| `product_id` | Unique product identifier | Primary key and duplicate detection |
| `product_name` | Product name | Human-readable display and search |
| `category` | Product category | Grouping, filtering, and category analysis |
| `price` | Unit price | Pricing metrics and inventory valuation |
| `quantity` | Units in stock | Stock availability and inventory totals |

## Week 2 Cleaning Summary

- **Original records:** 32 rows (`original_dataset.csv`)
- **Cleaned records:** 28 rows (`cleaned_dataset.csv`)
- Removed 2 exact duplicate rows (`product_id` `6` and `13`).
- Standardized whitespace and title-case formatting for `product_name` and `category`.
- Imputed missing `category` (`product_id` `26`) as `"Unknown"`.
- Coerced invalid `price` (`"invalid"` on `product_id` `29`) to `NaN` and imputed missing `price` values (`product_id` `13` and `29`) with the median of valid nonnegative prices (`80.0`).
- Imputed missing `quantity` (`product_id` `15`) as `0`.
- Removed 2 records with invalid negative values (`product_id` `23` with `price = -45` and `product_id` `28` with `quantity = -3`).

## SQLite Database Schema

- **Database:** `database/project.db`
- **Table:** `products`

| Column | SQLite Type | Constraints |
|---|---|---|
| `product_id` | `INTEGER` | `PRIMARY KEY` |
| `product_name` | `TEXT` | `NOT NULL` |
| `category` | `TEXT` | `NOT NULL` |
| `price` | `REAL` | `NOT NULL CHECK (price >= 0)` |
| `quantity` | `INTEGER` | `NOT NULL CHECK (quantity >= 0)` |

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Open and run `data_preprocessing/data_exploration_week_1.ipynb` and `data_preprocessing/data_cleaning_week_2.ipynb` in order.
