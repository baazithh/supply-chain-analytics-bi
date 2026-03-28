import pandas as pd
from faker import Faker
import random

def generate_logistics_data(num_rows=5000):
    fake = Faker()
    data = []
    
    products = ['AI Chips', 'Sensors']
    warehouses = ['Kerala', 'Tokyo', 'Berlin']
    statuses = ['Delivered', 'Delayed', 'Cancelled']
    
    for _ in range(num_rows):
        order_id = fake.unique.uuid4()
        date = fake.date_between(start_date='-2y', end_date='today')
        product = random.choice(products)
        warehouse = random.choice(warehouses)
        
        shipping_cost = round(random.uniform(50.0, 500.0), 2)
        revenue = round(random.uniform(1000.0, 10000.0), 2)
        
        status = random.choices(statuses, weights=[0.7, 0.2, 0.1])[0]
        
        data.append([order_id, date, product, warehouse, shipping_cost, revenue, status])
        
    df = pd.DataFrame(data, columns=['Order_ID', 'Date', 'Product', 'Warehouse', 'Shipping_Cost', 'Revenue', 'Status'])
    df.to_csv('logistics_data.csv', index=False)
    print(f"Successfully generated {num_rows} rows and saved to 'logistics_data.csv'.")

if __name__ == "__main__":
    generate_logistics_data()
