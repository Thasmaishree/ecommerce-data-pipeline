"""
Ingest synthetic ecommerce data into SQLite database.
This script reads CSV files and creates a normalized database schema.
"""

import pandas as pd
import sqlite3
from pathlib import Path

def create_database_schema(conn):
    """Create database tables with proper relationships."""
    cursor = conn.cursor()
    
    # Create Customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            address TEXT,
            city TEXT,
            state TEXT,
            zip_code TEXT,
            country TEXT,
            created_at DATE
        )
    ''')
    
    # Create Products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT,
            price REAL NOT NULL,
            cost REAL,
            stock_quantity INTEGER,
            description TEXT,
            created_at DATE
        )
    ''')
    
    # Create Orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date DATE NOT NULL,
            status TEXT,
            shipping_address TEXT,
            shipping_city TEXT,
            shipping_state TEXT,
            shipping_zip TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    ''')
    
    # Create Order Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')
    
    # Create Payments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_method TEXT,
            amount REAL NOT NULL,
            payment_date DATE,
            status TEXT,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    ''')
    
    conn.commit()
    print("✓ Database schema created successfully")

def ingest_data(conn):
    """Load data from CSV files into database tables."""
    data_dir = Path('data')
    
    # Read and insert Customers
    print("Loading customers...")
    customers_df = pd.read_csv(data_dir / 'customers.csv')
    customers_df.to_sql('customers', conn, if_exists='replace', index=False)
    print(f"  ✓ Inserted {len(customers_df)} customers")
    
    # Read and insert Products
    print("Loading products...")
    products_df = pd.read_csv(data_dir / 'products.csv')
    products_df.to_sql('products', conn, if_exists='replace', index=False)
    print(f"  ✓ Inserted {len(products_df)} products")
    
    # Read and insert Orders
    print("Loading orders...")
    orders_df = pd.read_csv(data_dir / 'orders.csv')
    orders_df.to_sql('orders', conn, if_exists='replace', index=False)
    print(f"  ✓ Inserted {len(orders_df)} orders")
    
    # Read and insert Order Items
    print("Loading order items...")
    order_items_df = pd.read_csv(data_dir / 'order_items.csv')
    order_items_df.to_sql('order_items', conn, if_exists='replace', index=False)
    print(f"  ✓ Inserted {len(order_items_df)} order items")
    
    # Read and insert Payments
    print("Loading payments...")
    payments_df = pd.read_csv(data_dir / 'payments.csv')
    payments_df.to_sql('payments', conn, if_exists='replace', index=False)
    print(f"  ✓ Inserted {len(payments_df)} payments")
    
    conn.commit()

def main():
    """Main execution function."""
    # Create data directory if it doesn't exist
    Path('data').mkdir(exist_ok=True)
    
    # Connect to SQLite database
    db_path = 'ecommerce.db'
    print(f"Connecting to database: {db_path}")
    conn = sqlite3.connect(db_path)
    
    try:
        # Create schema
        create_database_schema(conn)
        
        # Ingest data
        print("\nStarting data ingestion...")
        ingest_data(conn)
        
        # Verify data
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM customers")
        customer_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM products")
        product_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM orders")
        order_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM order_items")
        item_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM payments")
        payment_count = cursor.fetchone()[0]
        
        print("\n✅ Data ingestion completed successfully!")
        print(f"\nDatabase Statistics:")
        print(f"  - Customers: {customer_count}")
        print(f"  - Products: {product_count}")
        print(f"  - Orders: {order_count}")
        print(f"  - Order Items: {item_count}")
        print(f"  - Payments: {payment_count}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        conn.rollback()
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    main()

