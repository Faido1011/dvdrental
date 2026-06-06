import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

def run_advanced_analysis():
    print("=" * 70)
    print("             PART C (ADVANCED): BUSINESS INTELLIGENCE ANALYSIS")
    print("=" * 70)
    
    # 1. Initialize Connection
    conn_string = "postgresql://postgres:postgres@localhost:5432/warehouse"
    engine = create_engine(conn_string)
    
    # Ensure export directories exist
    os.makedirs("exports/tables", exist_ok=True)
    os.makedirs("exports/plots", exist_ok=True)
    
    # --- TASK 1: TOP CUSTOMER LIFETIME VALUE (CLV) ANALYSIS ---
    print("[INFO] Computing Customer Lifetime Value metrics...")
    query_clv = """
        SELECT 
            c.customer_id, 
            CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
            COUNT(p.payment_id) AS total_rentals_placed,
            SUM(p.amount) AS lifetime_value_spent,
            ROUND(AVG(p.amount), 2) AS average_ticket_size
        FROM customer c
        JOIN payment p ON c.customer_id = p.customer_id
        GROUP BY c.customer_id, c.first_name, c.last_name
        ORDER BY lifetime_value_spent DESC
        LIMIT 15;
    """
    df_clv = pd.read_sql_query(query_clv, engine)
    df_clv.to_csv("exports/tables/top_customer_clv.csv", index=False)
    print("[SUCCESS] Top 15 CLV leaders exported to 'exports/tables/top_customer_clv.csv'")
    
    # Plot 1: Top Customer Revenue Contributions
    plt.figure(figsize=(12, 6))
    sns.barplot(x='lifetime_value_spent', y='customer_name', data=df_clv, palette='coolwarm')
    plt.title('Top 15 Most Profitable Customers (Lifetime Revenue Contribution)', fontsize=14, pad=15)
    plt.xlabel('Total Lifetime Spent ($)', fontsize=11)
    plt.ylabel('Customer Name', fontsize=11)
    plt.tight_layout()
    plt.savefig('exports/plots/customer_clv_ranking.png', dpi=300)
    plt.close()
    print("[PLOT SAVED] CLV leader chart -> exports/plots/customer_clv_ranking.png")
    
    # --- TASK 2: WEEKLY TRANSACTIONAL REVENUE VELOCITY ---
    print("\n[INFO] Gathering chronological revenue stream velocities...")
    query_trends = """
        SELECT 
            DATE_TRUNC('week', payment_date) AS transaction_week,
            SUM(amount) AS weekly_revenue,
            COUNT(payment_id) AS transactional_volume
        FROM payment
        GROUP BY DATE_TRUNC('week', payment_date)
        ORDER BY transaction_week ASC;
    """
    df_trends = pd.read_sql_query(query_trends, engine)
    # Ensure date string column formatting is perfectly clean
    df_trends['transaction_week'] = pd.to_datetime(df_trends['transaction_week']).dt.strftime('%Y-%m-%d')
    df_trends.to_csv("exports/tables/weekly_revenue_trends.csv", index=False)
    print("[SUCCESS] Revenue timelines exported to 'exports/tables/weekly_revenue_trends.csv'")
    
    # Plot 2: Historical Timeline Revenue Velocity Trendline
    plt.figure(figsize=(14, 5))
    sns.lineplot(x='transaction_week', y='weekly_revenue', data=df_trends, marker='o', color='firebrick', linewidth=2.5)
    plt.xticks(rotation=45)
    plt.title('Chronological Weekly Store Revenue Flow Analysis', fontsize=14, pad=15)
    plt.xlabel('Transaction Processing Week (Start Date)', fontsize=11)
    plt.ylabel('Total Weekly Gross Revenue ($)', fontsize=11)
    plt.tight_layout()
    plt.savefig('exports/plots/weekly_revenue_trends.png', dpi=300)
    plt.close()
    print("[PLOT SAVED] Revenue timeline line chart -> exports/plots/weekly_revenue_trends.png")
    
    print("\n" + "=" * 70)
    print("         ADVANCED BI DATA ANALYSIS SCRIPTS EXECUTED")
    print("=" * 70)

if __name__ == "__main__":
    run_advanced_analysis()