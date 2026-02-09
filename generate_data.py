import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()

NUM_CUSTOMERS = 5000
NUM_PRODUCTS = 100
NUM_SALES = 50000

# Customers
customers = []
for i in range(NUM_CUSTOMERS):
    customers.append({
        "customer_id": i+1,
        "customer_name": fake.name(),
        "region": random.choice(["North", "South", "East", "West"]),
        "signup_date": fake.date_between(start_date='-3y', end_date='today')
    })

customers_df = pd.DataFrame(customers)

# Products
products = []
for i in range(NUM_PRODUCTS):
    products.append({
        "product_id": i+1,
        "product_name": fake.word(),
        "category": random.choice(["Electronics", "Clothing", "Furniture"]),
        "price": round(random.uniform(10, 500), 2)
    })

products_df = pd.DataFrame(products)

# Sales
sales = []
for i in range(NUM_SALES):
    product = random.choice(products)
    sales.append({
        "order_id": i+1,
        "customer_id": random.randint(1, NUM_CUSTOMERS),
        "product_id": product["product_id"],
        "quantity": random.randint(1, 5),
        "order_date": fake.date_between(start_date='-2y', end_date='today')
    })

sales_df = pd.DataFrame(sales)

# Save
customers_df.to_csv("data/raw/customers.csv", index=False)
products_df.to_csv("data/raw/products.csv", index=False)
sales_df.to_csv("data/raw/sales.csv", index=False)

print("Data generated successfully")
