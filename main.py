"""
Main script to run the complete ecommerce data pipeline.
This script orchestrates data generation, database ingestion, and query execution.
"""

import subprocess
import sys
from pathlib import Path

def main():
    """Run the complete pipeline."""
    print("="*80)
    print("Ecommerce Data Pipeline")
    print("="*80)
    
    # Step 1: Generate synthetic data
    print("\n[Step 1/3] Generating synthetic ecommerce data...")
    print("-"*80)
    try:
        subprocess.run([sys.executable, "generate_data.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error generating data: {e}")
        return 1
    
    # Step 2: Ingest data into SQLite
    print("\n[Step 2/3] Ingesting data into SQLite database...")
    print("-"*80)
    try:
        subprocess.run([sys.executable, "ingest_to_db.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error ingesting data: {e}")
        return 1
    
    # Step 3: Run SQL queries
    print("\n[Step 3/3] Executing SQL queries...")
    print("-"*80)
    try:
        subprocess.run([sys.executable, "run_queries.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error executing queries: {e}")
        return 1
    
    print("\n" + "="*80)
    print("✅ Pipeline completed successfully!")
    print("="*80)
    print("\nGenerated files:")
    print("  - data/customers.csv")
    print("  - data/products.csv")
    print("  - data/orders.csv")
    print("  - data/order_items.csv")
    print("  - data/payments.csv")
    print("  - ecommerce.db (SQLite database)")
    print("\nYou can now:")
    print("  1. Review the generated CSV files in the 'data' directory")
    print("  2. Explore the SQLite database: sqlite3 ecommerce.db")
    print("  3. Run queries: python run_queries.py")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

