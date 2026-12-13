# E-Commerce ETL & Analytics Dashboard

An end-to-end Python, SQLite, and Streamlit project that generates realistic Indian e-commerce order data, runs an automated ETL cleaning pipeline, and visualizes sales KPIs interactively.

![Dashboard Preview](assets/dashboard_mockup.png)

## What It Does

1. **Synthetic Order Generation (`data_generator.py`):** Uses `Faker('en_IN')` to create 50,000 simulated e-commerce transactions across 5 categories (`Electronics`, `Clothing`, `Home & Kitchen`, `Books`, `Beauty`) over a 1-year window, intentionally introducing ~2% missing `quantity` values to test cleaning logic.
2. **ETL Pipeline (`etl_pipeline.py`):** Reads `raw_sales_data.csv`, imputes missing quantities, enforces data types, computes `total_revenue` and date dimensions (`order_year`, `order_month`, `order_month_name`), and loads the `sales_data` table into `ecommerce_db.sqlite` via SQLAlchemy.
3. **Interactive Dashboard (`app.py`):** Connects to `ecommerce_db.sqlite` with SQL and renders category, payment-method, city, and monthly revenue breakdowns using Streamlit and Plotly.

## Tech Stack

- Python (`pandas`, `Faker`, `SQLAlchemy`)
- SQL & SQLite (`sqlite3`)
- Streamlit & Plotly

## Run Locally

```bash
pip install -r requirements.txt
python data_generator.py
python etl_pipeline.py
streamlit run app.py
```
