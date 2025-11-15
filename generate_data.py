"""
Generate synthetic ecommerce data for database ingestion.
Creates 5 data files: customers, products, orders, order_items, and payments.
"""

import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()
Faker.seed(42)
random.seed(42)

# Configuration
NUM_CUSTOMERS = 1000
NUM_PRODUCTS = 200
NUM_ORDERS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

print("Generating synthetic ecommerce data...")

# 1. Generate Customers Data
print("Generating customers...")
customers = []
for i in range(1, NUM_CUSTOMERS + 1):
    customers.append({
        'customer_id': i,
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'address': fake.street_address(),
        'city': fake.city(),
        'state': fake.state_abbr(),
        'zip_code': fake.zipcode(),
        'country': 'USA',
        'created_at': fake.date_between(start_date=START_DATE, end_date=END_DATE)
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv('data/customers.csv', index=False)
print(f"✓ Generated {len(customers_df)} customers")

# 2. Generate Products Data
print("Generating products...")
product_categories = ['Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports', 
                     'Toys', 'Food', 'Beauty', 'Automotive', 'Health']
products = []
for i in range(1, NUM_PRODUCTS + 1):
    category = random.choice(product_categories)
    base_price = round(random.uniform(10, 500), 2)
    products.append({
        'product_id': i,
        'product_name': fake.catch_phrase(),
        'category': category,
        'price': base_price,
        'cost': round(base_price * random.uniform(0.4, 0.7), 2),
        'stock_quantity': random.randint(0, 1000),
        'description': fake.text(max_nb_chars=200),
        'created_at': fake.date_between(start_date=START_DATE, end_date=END_DATE)
    })

products_df = pd.DataFrame(products)
products_df.to_csv('data/products.csv', index=False)
print(f"✓ Generated {len(products_df)} products")

# 3. Generate Orders Data
print("Generating orders...")
orders = []
order_date_range = END_DATE - START_DATE
for i in range(1, NUM_ORDERS + 1):
    customer_id = random.randint(1, NUM_CUSTOMERS)
    order_date = START_DATE + timedelta(days=random.randint(0, order_date_range.days))
    statuses = ['pending', 'processing', 'shipped', 'delivered', 'cancelled']
    orders.append({
        'order_id': i,
        'customer_id': customer_id,
        'order_date': order_date.strftime('%Y-%m-%d'),
        'status': random.choice(statuses),
        'shipping_address': fake.street_address(),
        'shipping_city': fake.city(),
        'shipping_state': fake.state_abbr(),
        'shipping_zip': fake.zipcode()
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv('data/orders.csv', index=False)
print(f"✓ Generated {len(orders_df)} orders")

# 4. Generate Order Items Data
print("Generating order items...")
order_items = []
item_id = 1
for order in orders:
    num_items = random.randint(1, 5)
    products_in_order = random.sample(range(1, NUM_PRODUCTS + 1), min(num_items, NUM_PRODUCTS))
    
    for product_id in products_in_order:
        quantity = random.randint(1, 10)
        product = products_df[products_df['product_id'] == product_id].iloc[0]
        unit_price = product['price']
        order_items.append({
            'item_id': item_id,
            'order_id': order['order_id'],
            'product_id': product_id,
            'quantity': quantity,
            'unit_price': unit_price,
            'total_price': round(quantity * unit_price, 2)
        })
        item_id += 1

order_items_df = pd.DataFrame(order_items)
order_items_df.to_csv('data/order_items.csv', index=False)
print(f"✓ Generated {len(order_items_df)} order items")

# 5. Generate Payments Data
print("Generating payments...")
payment_methods = ['credit_card', 'debit_card', 'paypal', 'apple_pay', 'google_pay']
payments = []
payment_id = 1

for order in orders:
    if order['status'] != 'cancelled':
        # Calculate order total from order items
        order_total = order_items_df[order_items_df['order_id'] == order['order_id']]['total_price'].sum()
        
        payment_date = datetime.strptime(order['order_date'], '%Y-%m-%d') + timedelta(days=random.randint(0, 3))
        payments.append({
            'payment_id': payment_id,
            'order_id': order['order_id'],
            'payment_method': random.choice(payment_methods),
            'amount': round(order_total, 2),
            'payment_date': payment_date.strftime('%Y-%m-%d'),
            'status': 'completed' if order['status'] != 'pending' else 'pending'
        })
        payment_id += 1

payments_df = pd.DataFrame(payments)
payments_df.to_csv('data/payments.csv', index=False)
print(f"✓ Generated {len(payments_df)} payments")

print("\n✅ All data files generated successfully!")
print("\nGenerated files:")
print("  - data/customers.csv")
print("  - data/products.csv")
print("  - data/orders.csv")
print("  - data/order_items.csv")
print("  - data/payments.csv")

