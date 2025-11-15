"""
Execute SQL queries that join multiple tables and generate output.
This script demonstrates complex SQL queries on the ecommerce database.
"""

import sqlite3
import pandas as pd

def execute_query(conn, query, description):
    """Execute a SQL query and display results."""
    print(f"\n{'='*80}")
    print(f"Query: {description}")
    print(f"{'='*80}")
    print(query)
    print(f"\n{'='*80}")
    
    df = pd.read_sql_query(query, conn)
    print(f"\nResults ({len(df)} rows):")
    print(df.to_string(index=False))
    print(f"\n")

def main():
    """Main execution function."""
    db_path = 'ecommerce.db'
    print("Connecting to ecommerce database...")
    conn = sqlite3.connect(db_path)
    
    try:
        # Query 1: Customer Order Summary with Total Revenue
        query1 = '''
            SELECT 
                c.customer_id,
                c.first_name || ' ' || c.last_name AS customer_name,
                c.email,
                c.city,
                COUNT(DISTINCT o.order_id) AS total_orders,
                COUNT(oi.item_id) AS total_items_purchased,
                SUM(oi.total_price) AS total_revenue,
                AVG(oi.total_price) AS avg_order_value
            FROM customers c
            INNER JOIN orders o ON c.customer_id = o.customer_id
            INNER JOIN order_items oi ON o.order_id = oi.order_id
            GROUP BY c.customer_id, c.first_name, c.last_name, c.email, c.city
            HAVING total_orders > 3
            ORDER BY total_revenue DESC
            LIMIT 20;
        '''
        execute_query(conn, query1, 
                     "Top 20 Customers by Revenue (with order details)")
        
        # Query 2: Product Performance Analysis
        query2 = '''
            SELECT 
                p.product_id,
                p.product_name,
                p.category,
                p.price,
                COUNT(oi.item_id) AS times_ordered,
                SUM(oi.quantity) AS total_quantity_sold,
                SUM(oi.total_price) AS total_revenue,
                SUM(oi.total_price) - (SUM(oi.quantity) * p.cost) AS total_profit,
                p.stock_quantity AS remaining_stock
            FROM products p
            INNER JOIN order_items oi ON p.product_id = oi.product_id
            GROUP BY p.product_id, p.product_name, p.category, p.price, p.cost, p.stock_quantity
            ORDER BY total_revenue DESC
            LIMIT 15;
        '''
        execute_query(conn, query2, 
                     "Top 15 Products by Revenue and Profit Analysis")
        
        # Query 3: Monthly Sales Report
        query3 = '''
            SELECT 
                strftime('%Y-%m', o.order_date) AS month,
                COUNT(DISTINCT o.order_id) AS total_orders,
                COUNT(DISTINCT o.customer_id) AS unique_customers,
                SUM(oi.total_price) AS monthly_revenue,
                AVG(oi.total_price) AS avg_order_value,
                SUM(p.amount) AS total_payments_received
            FROM orders o
            INNER JOIN order_items oi ON o.order_id = oi.order_id
            LEFT JOIN payments p ON o.order_id = p.order_id
            GROUP BY strftime('%Y-%m', o.order_date)
            ORDER BY month DESC;
        '''
        execute_query(conn, query3, 
                     "Monthly Sales Report with Payment Information")
        
        # Query 4: Order Status Analysis with Payment Details
        query4 = '''
            SELECT 
                o.status AS order_status,
                COUNT(DISTINCT o.order_id) AS order_count,
                SUM(oi.total_price) AS total_order_value,
                COUNT(DISTINCT p.payment_id) AS payments_received,
                SUM(p.amount) AS total_paid,
                AVG(oi.total_price) AS avg_order_value,
                COUNT(DISTINCT o.customer_id) AS unique_customers
            FROM orders o
            LEFT JOIN order_items oi ON o.order_id = oi.order_id
            LEFT JOIN payments p ON o.order_id = p.order_id AND p.status = 'completed'
            GROUP BY o.status
            ORDER BY order_count DESC;
        '''
        execute_query(conn, query4, 
                     "Order Status Analysis with Payment Summary")
        
        # Query 5: Category Performance with Customer Demographics
        query5 = '''
            SELECT 
                p.category,
                COUNT(DISTINCT oi.product_id) AS products_in_category,
                COUNT(oi.item_id) AS total_items_sold,
                SUM(oi.quantity) AS total_quantity_sold,
                SUM(oi.total_price) AS category_revenue,
                COUNT(DISTINCT o.customer_id) AS unique_customers,
                AVG(oi.total_price) AS avg_item_value,
                COUNT(DISTINCT c.state) AS states_served
            FROM products p
            INNER JOIN order_items oi ON p.product_id = oi.product_id
            INNER JOIN orders o ON oi.order_id = o.order_id
            INNER JOIN customers c ON o.customer_id = c.customer_id
            GROUP BY p.category
            ORDER BY category_revenue DESC;
        '''
        execute_query(conn, query5, 
                     "Category Performance Analysis with Customer Demographics")
        
        # Query 6: Payment Method Analysis
        query6 = '''
            SELECT 
                p.payment_method,
                COUNT(p.payment_id) AS transaction_count,
                SUM(p.amount) AS total_amount,
                AVG(p.amount) AS avg_transaction_amount,
                COUNT(DISTINCT o.customer_id) AS unique_customers,
                MIN(p.payment_date) AS first_payment,
                MAX(p.payment_date) AS last_payment
            FROM payments p
            INNER JOIN orders o ON p.order_id = o.order_id
            WHERE p.status = 'completed'
            GROUP BY p.payment_method
            ORDER BY total_amount DESC;
        '''
        execute_query(conn, query6, 
                     "Payment Method Analysis and Statistics")
        
        # Query 7: Customer Lifetime Value Analysis
        query7 = '''
            SELECT 
                c.customer_id,
                c.first_name || ' ' || c.last_name AS customer_name,
                c.city || ', ' || c.state AS location,
                MIN(o.order_date) AS first_order_date,
                MAX(o.order_date) AS last_order_date,
                COUNT(DISTINCT o.order_id) AS total_orders,
                SUM(oi.total_price) AS lifetime_value,
                AVG(oi.total_price) AS avg_order_value,
                COUNT(DISTINCT p.payment_method) AS payment_methods_used,
                SUM(CASE WHEN o.status = 'delivered' THEN 1 ELSE 0 END) AS successful_orders
            FROM customers c
            INNER JOIN orders o ON c.customer_id = o.customer_id
            INNER JOIN order_items oi ON o.order_id = oi.order_id
            LEFT JOIN payments p ON o.order_id = p.order_id
            GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state
            HAVING lifetime_value > 1000
            ORDER BY lifetime_value DESC
            LIMIT 25;
        '''
        execute_query(conn, query7, 
                     "Top 25 Customers by Lifetime Value (LTV)")
        
        print("\n✅ All queries executed successfully!")
        
    except Exception as e:
        print(f"❌ Error executing queries: {e}")
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    main()

