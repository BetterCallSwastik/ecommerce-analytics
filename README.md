# Commerce Intelligence — E-Commerce SQL Analytics

A relational database and interactive business intelligence dashboard for analyzing retail sales, customer behavior and inventory. Built with SQLite, Python and Streamlit. All records are reproducible synthetic demonstration data, not actual company transactions.

## Results from the sample dataset

| Metric | Value |
|---|---:|
| Total completed sales | ₹46,77,210 |
| Completed orders | 501 |
| Active customers | 95 |
| Average order value | ₹9,335.75 |
| Repeat buyer rate | 95.79% |

## Quick start

```bash
python build.py
pip install -r requirements.txt
streamlit run app.py
```

Python 3.9+ recommended. The database is also included, so you can open `ecommerce.db` in DB Browser for SQLite and execute individual statements from `queries.sql` without installing dashboard dependencies. Running `build.py` replaces the local demonstration database and exports all query results.

## Database design

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : references
```

100 customers, 15 products, 600 orders and their line items. Primary and foreign keys, composite keys, check constraints, indexes and a reusable completed-sales view enforce structure and support analytics. Historical unit prices are stored in order items. Stock is a demonstration snapshot, not a live inventory ledger.

## SQL analyses

1. Executive KPIs and average order value
2. Monthly revenue growth with LAG
3. Category performance
4. Customer ranking with DENSE_RANK
5. Customer segmentation with CASE and LEFT JOIN
6. Above-average product revenue with a subquery
7. Low stock inventory
8. Order status distribution
9. City-wise revenue
10. Repeat buyer rate
11. Cumulative revenue with a window function
12. Inactive customers using NOT EXISTS

Revenue excludes cancelled and pending orders. Repeat buyer rate is calculated among customers with at least one completed order. All amounts are INR. High repeat rate reflects synthetic data generation and should not be interpreted as real market behavior.

## Repository structure

- `schema.sql` — tables, constraints, indexes and view
- `queries.sql` — twelve business analyses
- `build.py` — reproducible dataset generator, integrity checks and CSV exports
- `ecommerce.db` — ready-to-query database
- `app.py` — interactive dashboard with category filtering and SQL explorer
- `results/` — actual query outputs
- `requirements.txt` — dashboard dependencies

## Validation

The build checks database integrity, foreign keys and order count, and executes every analytical query. Dashboard source is provided for local execution.

## Extensions

Possible extensions include payment and shipment tables, cohort retention analysis, inventory transactions and migration to PostgreSQL.
# ecommerce-analytics
