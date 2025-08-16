import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os


def create_sample_database():
    """Create a sample sales database with test data"""
    print(" Creating sample sales database...")
    
    
    conn = sqlite3.connect("sales_data.db")
    cursor = conn.cursor()
    
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            sale_date TEXT NOT NULL
        )
    """)
    
   
    sample_data = [
        ('Laptop', 5, 999.99, '2024-01-15'),
        ('Mouse', 15, 29.99, '2024-01-16'),
        ('Keyboard', 10, 79.99, '2024-01-17'),
        ('Monitor', 8, 299.99, '2024-01-18'),
        ('Laptop', 3, 999.99, '2024-01-19'),
        ('Mouse', 25, 29.99, '2024-01-20'),
        ('Headphones', 12, 149.99, '2024-01-21'),
        ('Keyboard', 7, 79.99, '2024-01-22'),
        ('Monitor', 4, 299.99, '2024-01-23'),
        ('Headphones', 8, 149.99, '2024-01-24')
    ]
    
   
    cursor.executemany("""
        INSERT INTO sales (product, quantity, price, sale_date)
        VALUES (?, ?, ?, ?)
    """, sample_data)
    
    conn.commit()
    conn.close()
    print(" Database created successfully with sample data!")
    print()


def analyze_sales_data():
    """Connect to database and perform sales analysis"""
    print("Connecting to database and running SQL queries...")
    
   
    conn = sqlite3.connect("sales_data.db")
    
   
    print("\n  Sales Summary by Product")
    print("=" * 50)
    
    query1 = """
        SELECT 
            product,
            SUM(quantity) AS total_quantity,
            SUM(quantity * price) AS total_revenue,
            AVG(price) AS avg_price
        FROM sales 
        GROUP BY product 
        ORDER BY total_revenue DESC
    """
    
    
    df_summary = pd.read_sql_query(query1, conn)
    print(df_summary)
    print()
    
   
    print(" Overall Sales Statistics")
    print("=" * 50)
    
    query2 = """
        SELECT 
            COUNT(*) as total_transactions,
            SUM(quantity) as total_items_sold,
            SUM(quantity * price) as total_revenue,
            AVG(quantity * price) as avg_transaction_value
        FROM sales
    """
    
    df_stats = pd.read_sql_query(query2, conn)
    print(df_stats)
    print()
    
   
    print("  Raw Sales Data Sample")
    print("=" * 50)
    
    query3 = """
        SELECT * FROM sales 
        ORDER BY sale_date DESC 
        LIMIT 5
    """
    
    df_recent = pd.read_sql_query(query3, conn)
    print(df_recent)
    print()
    
    conn.close()
    return df_summary, df_stats


def create_visualizations(df_summary):
    """Create bar charts from the sales data"""
    print(" Creating visualizations...")
    
    
    plt.style.use('default')
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    
    ax1.bar(df_summary['product'], df_summary['total_revenue'], 
            color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
    ax1.set_title('Total Revenue by Product', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Product')
    ax1.set_ylabel('Revenue ($)')
    ax1.tick_params(axis='x', rotation=45)
    
    
    for i, v in enumerate(df_summary['total_revenue']):
        ax1.text(i, v + 50, f'${v:,.0f}', ha='center', va='bottom')
    
    
    ax2.bar(df_summary['product'], df_summary['total_quantity'],
            color=['#A8E6CF', '#FFB6C1', '#D4E157', '#FF8A65', '#CE93D8'])
    ax2.set_title('Total Quantity Sold by Product', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Product')
    ax2.set_ylabel('Quantity Sold')
    ax2.tick_params(axis='x', rotation=45)
    
  
    for i, v in enumerate(df_summary['total_quantity']):
        ax2.text(i, v + 0.5, str(v), ha='center', va='bottom')
    
    plt.tight_layout()
    
    
    chart_filename = "sales_analysis_chart.png"
    plt.savefig(chart_filename, dpi=300, bbox_inches='tight')
    print(f" Chart saved as '{chart_filename}'")
    plt.show()
    print()


def print_insights(df_summary, df_stats):
    """Print key insights from the analysis"""
    print("  Key Insights")
    print("=" * 50)
    
    # Find top performers
    top_revenue_product = df_summary.loc[df_summary['total_revenue'].idxmax()]
    top_quantity_product = df_summary.loc[df_summary['total_quantity'].idxmax()]
    
    total_revenue = df_stats['total_revenue'].iloc[0]
    total_items = df_stats['total_items_sold'].iloc[0]
    avg_transaction = df_stats['avg_transaction_value'].iloc[0]
    
    print(f"Top Revenue Product: {top_revenue_product['product']} (${top_revenue_product['total_revenue']:,.2f})")
    print(f"Top Quantity Product: {top_quantity_product['product']} ({top_quantity_product['total_quantity']} units)")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Items Sold: {total_items}")
    print(f"Average Transaction Value: ${avg_transaction:.2f}")
    print()
    
    print("Product Performance Breakdown:")
  
    for _, row in df_summary.iterrows():
        revenue_percent = (row['total_revenue'] / total_revenue) * 100
        print(f"   • {row['product']}: {row['total_quantity']} units, "
              f"${row['total_revenue']:,.2f} ({revenue_percent:.1f}% of total revenue)")


def main():
    """Main function to run the complete sales analysis"""
    print("Sales Data Analysis with SQLite and Python")
    print("=" * 60)
    print()
    
    create_sample_database()
    
    df_summary, df_stats = analyze_sales_data()
    
    create_visualizations(df_summary)
    

    print_insights(df_summary, df_stats)
    
    print(" Analysis complete! Check the generated chart and database file.")


if __name__ == "__main__":
    main()