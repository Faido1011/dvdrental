import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

def run_data_relationships():
    print("=" * 70)
    print("         PART C (EXTENDED): DATA RELATIONSHIPS & JOINS")
    print("=" * 70)
    
    # 1. Initialize Connection
    conn_string = "postgresql://postgres:postgres@localhost:5432/warehouse"
    engine = create_engine(conn_string)
    
    # Ensure export directories exist
    os.makedirs("exports/tables", exist_ok=True)
    os.makedirs("exports/plots", exist_ok=True)
    
    # --- ANALYSIS 1: CATEGORY POPULARITY (Multi-table Join) ---
    print("[INFO] Joining film, film_category, and category to analyze genres...")
    query_category = """
        SELECT c.name AS category_name, COUNT(r.rental_id) AS total_rentals
        FROM category c
        JOIN film_category fc ON c.category_id = fc.category_id
        JOIN inventory i ON fc.film_id = i.film_id
        JOIN rental r ON i.inventory_id = r.inventory_id
        GROUP BY c.name
        ORDER BY total_rentals DESC;
    """
    df_category = pd.read_sql_query(query_category, engine)
    df_category.to_csv("exports/tables/category_rental_demand.csv", index=False)
    print("[SUCCESS] Exported category demand to 'exports/tables/category_rental_demand.csv'")
    
    # Plot 1: Category Popularity Bar Chart
    plt.figure(figsize=(12, 6))
    sns.barplot(x='total_rentals', y='category_name', data=df_category, palette='viridis')
    plt.title('Rental Demand and Popularity Across Movie Categories', fontsize=14, pad=15)
    plt.xlabel('Total Number of Rentals', fontsize=11)
    plt.ylabel('Category / Genre', fontsize=11)
    plt.tight_layout()
    plt.savefig('exports/plots/category_demand_relationships.png', dpi=300)
    plt.close()
    print("[PLOT SAVED] Genre popularity bar chart -> exports/plots/category_demand_relationships.png")
    
    # --- ANALYSIS 2: CORRELATION BETWEEN NUMERICAL FEATURES ---
    print("\n[INFO] Extracting numerical fields to calculate correlation matrix...")
    df_numeric = pd.read_sql_query(
        "SELECT rental_duration, rental_rate, replacement_cost, length FROM film;", 
        engine
    )
    
    # Calculate the correlation matrix
    correlation_matrix = df_numeric.corr()
    print("\n=== CORRELATION MATRIX ===")
    print(correlation_matrix.round(3))
    
    # Plot 2: Correlation Heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".3f", linewidths=0.5, vmin=-1, vmax=1)
    plt.title('Correlation Matrix Heatmap: Film Attributes', fontsize=14, pad=15)
    plt.tight_layout()
    plt.savefig('exports/plots/film_attributes_correlation.png', dpi=300)
    plt.close()
    print("[PLOT SAVED] Correlation heatmap -> exports/plots/film_attributes_correlation.png")
    
    print("\n" + "=" * 70)
    print("         DATA RELATIONSHIP CHECKS COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    run_data_relationships()