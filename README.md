<h1 align="center">🛒 Real-Time E-Commerce Analytics Engine</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
</p>

> An end-to-end ETL pipeline and interactive analytics dashboard designed to process and visualize large-scale e-commerce transactional data in real-time.

<p align="center">
  <img src="assets/dashboard_mockup.png" width="100%" alt="E-Commerce Dashboard Mockup">
</p>

---

## 📌 Project Overview
The **Real-Time E-Commerce Analytics Engine** is a robust data engineering solution built to handle over **50,000+ transactional records**. The system ingests raw sales data, performs complex data cleaning and feature engineering using Pandas, loads it into a relational SQLite database, and serves the analytics via a live Streamlit dashboard.

The dashboard provides executives with instant access to critical KPIs such as **Revenue Trends, Average Order Value (AOV), and Category-wise Performance** through optimized, direct SQL queries.

---

## 🏗️ System Architecture

The pipeline follows a standard Extract, Transform, Load (ETL) architecture:

```mermaid
graph LR
    A[Raw CSV/JSON Data] -->|Extract| B(Pandas Dataframe)
    B -->|Transform| C{Data Cleaning & Feature Eng.}
    C -->|Load| D[(SQLite Data Warehouse)]
    D -->|SQL Queries| E[Streamlit Dashboard]
    E -->|Visualizes| F(Revenue Trends & KPIs)
    
    classDef database fill:#003B57,stroke:#fff,stroke-width:2px,color:#fff;
    classDef process fill:#150458,stroke:#fff,stroke-width:2px,color:#fff;
    classDef frontend fill:#FF4B4B,stroke:#fff,stroke-width:2px,color:#fff;
    
    class D database;
    class B,C process;
    class E,F frontend;
```

---

## 🚀 Key Features

- **Automated ETL Pipeline:** Seamlessly ingests unstructured/messy e-commerce data and transforms it into a structured relational format.
- **Advanced Data Cleaning:** Handles missing values, deduplication, and anomaly detection to ensure 99% data accuracy.
- **SQL-Driven Analytics:** Directly queries the database to calculate complex metrics (AOV, Customer Lifetime Value) on the fly.
- **Interactive UI:** A highly responsive Streamlit dashboard featuring Plotly charts for revenue tracking and geographical sales distribution.

---

## 🛠️ Tech Stack

- **Data Processing:** Python, Pandas, NumPy
- **Database / Storage:** SQLite (Relational DB)
- **Frontend / Visualization:** Streamlit, Plotly, Matplotlib
- **Version Control:** Git & GitHub

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kalyaninemadework-pixel/ecommerce-analytics-dashboard.git
   cd ecommerce-analytics-dashboard
   ```

2. **Create a Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the ETL Script (to generate database):**
   ```bash
   python src/etl_pipeline.py
   ```

5. **Launch the Dashboard:**
   ```bash
   streamlit run app.py
   ```

---
<p align="center"><i>Developed by <b>Kalyani Nemade</b> - Data Engineer & Analytics Specialist</i></p>
