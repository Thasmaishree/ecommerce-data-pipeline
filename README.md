# Ecommerce Data Pipeline

This project generates synthetic ecommerce data, ingests it into a SQLite database, and runs complex SQL queries with multiple table joins.

## Project Structure

```
.
├── main.py              # Main pipeline orchestrator
├── generate_data.py     # Generate synthetic ecommerce data
├── ingest_to_db.py      # Ingest data into SQLite database
├── run_queries.py       # Execute SQL queries with joins
├── requirements.txt     # Python dependencies
├── data/               # Generated CSV data files
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
└── ecommerce.db        # SQLite database (generated)
```

## Features

### 1. Synthetic Data Generation
Generates realistic ecommerce data across 5 CSV files:
- **customers.csv**: Customer information (1,000 records)
- **products.csv**: Product catalog (200 records)
- **orders.csv**: Customer orders (5,000 records)
- **order_items.csv**: Order line items (~15,000 records)
- **payments.csv**: Payment transactions (~4,500 records)

### 2. Database Ingestion
Creates a normalized SQLite database with:
- Proper table relationships and foreign keys
- Data integrity constraints
- Indexed primary keys

### 3. SQL Queries
Executes 7 complex queries with multiple table joins:
1. Top customers by revenue
2. Product performance analysis
3. Monthly sales reports
4. Order status analysis
5. Category performance
6. Payment method statistics
7. Customer lifetime value analysis

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd ecommerce-data-pipeline
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run Complete Pipeline
```bash
python main.py
```

This will:
1. Generate all synthetic data files
2. Ingest data into SQLite database
3. Execute all SQL queries and display results

### Run Individual Steps

**Generate data only:**
```bash
python generate_data.py
```

**Ingest data to database:**
```bash
python ingest_to_db.py
```

**Run queries:**
```bash
python run_queries.py
```

### Interactive Database Access
```bash
sqlite3 ecommerce.db
```

Example query:
```sql
SELECT * FROM customers LIMIT 5;
```

## Database Schema

```
customers (customer_id, first_name, last_name, email, ...)
    │
    └── orders (order_id, customer_id, order_date, status, ...)
            │
            ├── order_items (item_id, order_id, product_id, quantity, ...)
            │       │
            │       └── products (product_id, product_name, category, price, ...)
            │
            └── payments (payment_id, order_id, payment_method, amount, ...)
```

## Technologies Used

- **Python 3.8+**
- **Pandas**: Data manipulation and CSV handling
- **Faker**: Synthetic data generation
- **SQLAlchemy**: Database operations
- **SQLite**: Lightweight relational database

## Generated Data Statistics

- **Customers**: 1,000
- **Products**: 200 (across 10 categories)
- **Orders**: 5,000
- **Order Items**: ~15,000
- **Payments**: ~4,500

## Query Examples

### Top Customers by Revenue
```sql
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    SUM(oi.total_price) AS total_revenue
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id
ORDER BY total_revenue DESC
LIMIT 10;
```

### Category Performance
```sql
SELECT 
    p.category,
    SUM(oi.total_price) AS category_revenue,
    COUNT(DISTINCT o.customer_id) AS unique_customers
FROM products p
INNER JOIN order_items oi ON p.product_id = oi.product_id
INNER JOIN orders o ON oi.order_id = o.order_id
GROUP BY p.category
ORDER BY category_revenue DESC;
```

## License

MIT License

## Author

Generated using Cursor IDE

