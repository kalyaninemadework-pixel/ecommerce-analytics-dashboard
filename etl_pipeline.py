import pandas as pd
from sqlalchemy import create_engine
import os

def run_etl():
    print("Starting ETL Pipeline...")
    
    # 1. EXTRACT
    input_file = 'raw_sales_data.csv'
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found. Please run data_generator.py first.")
        return
        
    print(f"Extracting data from {input_file}...")
    df = pd.read_csv(input_file)
    print(f"Initial row count: {len(df)}")
    
    # 2. TRANSFORM
    print("Transforming data...")
    # Check for missing values
    missing_qty = df['quantity'].isnull().sum()
    print(f"Found {missing_qty} rows with missing quantity. Imputing with default value 1...")
    
    # Fill missing quantities with 1
    df['quantity'] = df['quantity'].fillna(1)
    
    # Ensure datatypes are correct
    df['quantity'] = df['quantity'].astype(int)
    df['price'] = df['price'].astype(float)
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # Feature Engineering: Calculate Total Revenue per order line
    df['total_revenue'] = df['price'] * df['quantity']
    
    # Add Year and Month columns for easier aggregation in SQL/Dashboard
    df['order_year'] = df['order_date'].dt.year
    df['order_month'] = df['order_date'].dt.month
    df['order_month_name'] = df['order_date'].dt.strftime('%b')
    
    print(f"Transformation complete. Final row count: {len(df)}")
    
    # 3. LOAD
    db_name = 'ecommerce_db.sqlite'
    print(f"Loading data into SQLite database: {db_name}...")
    
    engine = create_engine(f'sqlite:///{db_name}')
    
    # Write records stored in a dataframe to a SQL database
    df.to_sql('sales_data', con=engine, index=False, if_exists='replace')
    
    print("ETL Pipeline completed successfully! Data is ready for analysis.")

if __name__ == "__main__":
    run_etl()
