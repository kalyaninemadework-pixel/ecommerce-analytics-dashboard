import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

def generate_ecommerce_data(num_records=50000):
    print(f"Generating {num_records} rows of raw E-commerce data...")
    fake = Faker('en_IN') # Using Indian locale for realistic names and cities
    
    categories = {
        'Electronics': ['Smartphone', 'Laptop', 'Smartwatch', 'Headphones', 'Tablet'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Sweater'],
        'Home & Kitchen': ['Blender', 'Coffee Maker', 'Microwave', 'Vacuum Cleaner', 'Air Fryer'],
        'Books': ['Fiction Novel', 'Self-Help Book', 'Biography', 'Cookbook', 'Sci-Fi'],
        'Beauty': ['Lipstick', 'Face Wash', 'Moisturizer', 'Perfume', 'Sunscreen']
    }
    
    payment_methods = ['Credit Card', 'UPI', 'Debit Card', 'Net Banking', 'Cash on Delivery']
    
    data = []
    
    # Generate data over the last 1 year
    start_date = datetime.now() - timedelta(days=365)
    
    for i in range(num_records):
        category = random.choice(list(categories.keys()))
        product = random.choice(categories[category])
        
        # Base pricing logic based on category
        if category == 'Electronics':
            price = round(random.uniform(5000.0, 80000.0), 2)
        elif category == 'Clothing':
            price = round(random.uniform(500.0, 5000.0), 2)
        elif category == 'Home & Kitchen':
            price = round(random.uniform(1000.0, 15000.0), 2)
        elif category == 'Books':
            price = round(random.uniform(200.0, 1500.0), 2)
        else: # Beauty
            price = round(random.uniform(300.0, 3000.0), 2)
            
        quantity = random.randint(1, 5)
        
        # Generate random date and time
        random_days = random.randint(0, 365)
        order_date = start_date + timedelta(days=random_days, hours=random.randint(0, 23), minutes=random.randint(0, 59))
        
        record = {
            'order_id': fake.uuid4(),
            'customer_name': fake.name(),
            'customer_city': fake.city(),
            'product_category': category,
            'product_name': product,
            'price': price,
            'quantity': quantity,
            'payment_method': random.choice(payment_methods),
            'order_date': order_date.strftime('%Y-%m-%d %H:%M:%S')
        }
        data.append(record)
        
        if (i + 1) % 10000 == 0:
            print(f"Generated {i + 1} records...")
            
    df = pd.DataFrame(data)
    
    # Introduce some realistic messy data (null values) for the ETL pipeline to clean
    # Set ~2% of quantities to null
    num_missing = int(num_records * 0.02)
    missing_indices = random.sample(range(num_records), num_missing)
    df.loc[missing_indices, 'quantity'] = None
    
    # Save to CSV
    output_file = 'raw_sales_data.csv'
    df.to_csv(output_file, index=False)
    print(f"Data generation complete! Saved to {output_file}")

if __name__ == "__main__":
    generate_ecommerce_data(50000)
