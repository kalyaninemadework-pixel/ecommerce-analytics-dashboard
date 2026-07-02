# 🚀 Real-Time E-Commerce Data Analytics Engine

A production-grade Data Engineering and Analytics project that simulates a complete ETL (Extract, Transform, Load) pipeline for an e-commerce business. It generates massive amounts of raw transactional data, processes it via Python (Pandas), stores it in a SQL database, and visualizes KPIs through an interactive web dashboard.

## 🌟 Key Features
- **Data Generation:** Uses `Faker` to generate 50,000+ rows of realistic, slightly noisy e-commerce transactions.
- **ETL Pipeline:** 
  - *Extracts* raw data from CSV.
  - *Transforms* it using Pandas (imputing missing values, engineering new features like Revenue, optimizing data types).
  - *Loads* the clean data into a relational **SQLite Database** using SQLAlchemy.
- **Interactive Dashboard:** Built with **Streamlit** and **Plotly**. Connects directly to the SQLite database via SQL queries to display real-time metrics (Revenue, AOV, Trends) with dynamic sidebar filters.

## 🛠️ Tech Stack
- **Language:** Python 3.12
- **Data Processing:** Pandas, NumPy
- **Database:** SQLite, SQLAlchemy
- **Data Visualization:** Streamlit, Plotly Express
- **Mock Data Generation:** Faker

## 🚀 How to Run Locally

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Raw Data**
   ```bash
   python data_generator.py
   ```
   *(This will create a `raw_sales_data.csv` file with 50,000 rows).*

3. **Run the ETL Pipeline**
   ```bash
   python etl_pipeline.py
   ```
   *(This cleans the data and creates `ecommerce_db.sqlite`).*

4. **Launch the Dashboard**
   ```bash
   streamlit run app.py
   ```

## 📊 Dashboard Preview
The dashboard includes:
- **KPI Metrics:** Total Revenue, Total Orders, Average Order Value (AOV).
- **Trend Analysis:** Line charts for daily revenue trends.
- **Categorical Breakdown:** Bar charts for category performance.
- **Payment Distribution:** Pie chart for preferred payment methods.
- **Raw SQL View:** Ability to inspect the underlying relational data.

---
*Built with ❤️ by Kalyani - Data Engineer & AI Specialist*
