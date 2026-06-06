import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

def run_data_exploration():
    print("=" * 70)
    print("            PART C: DATA EXPLORATION & VISUALIZATION")
    print("=" * 70)
    
    # 1. Initialize DB Connection
    conn_string = "postgresql://postgres:postgres@localhost:5432/warehouse"
    engine = create_engine(conn_string)
    
    # Ensure export directories exist
    os.makedirs("exports/tables", exist_ok=True)
    os.makedirs("exports/plots", exist_ok=True)
    
    # --- TASK 1: MISSING VALUE ANALYSIS ---
    print("[INFO] Checking for missing values across main tables...")
    target_tables = ['film', 'customer', 'rental', 'payment']
    missing_report = []
    
    for table in target_tables:
        df = pd.read_sql_query(f"SELECT * FROM {table};", engine)
        null_counts = df.isnull().sum()
        
        # Log columns that actually contain null values
        for col, count in null_counts.items():
            missing_report.append({
                "Table": table,
                "Column": col,
                "Missing Values Count": count,
                "Percentage Missing (%)": round((count / len(df)) * 100, 2)
            })
            
    df_missing = pd.DataFrame(missing_report)
    df_missing.to_csv("exports/tables/missing_value_analysis.csv", index=False)
    print("[SUCCESS] Missing value profile exported to 'exports/tables/missing_value_analysis.csv'")
    
    # --- TASK 2: EXTRACT DATA & PLOT DISTRIBUTIONS ---
    print("\n[INFO] Pulling metrics for descriptive distributions...")
    df_films = pd.read_sql_query("SELECT title, rental_duration, rental_rate, replacement_cost, length FROM film;", engine)
    
    # Print clean terminal summaries
    print("\n=== FILM DATA NUMERICAL SUMMARY METRICS ===")
    print(df_films[['rental_rate', 'replacement_cost', 'length']].describe().round(2))
    
    # Configure plotting styles
    sns.set_theme(style="whitegrid")
    
    # Plot A: Distribution of Film Lengths (Histogram)
    plt.figure(figsize=(10, 5))
    sns.histplot(df_films['length'], bins=20, kde=True, color='royalblue')
    plt.title('Distribution of Movie Lengths (Minutes)', fontsize=14, pad=15)
    plt.xlabel('Length (Minutes)', fontsize=11)
    plt.ylabel('Frequency', fontsize=11)
    plt.tight_layout()
    plt.savefig('exports/plots/film_length_distribution.png', dpi=300)
    plt.close()
    print("[PLOT SAVED] Movie length histogram -> exports/plots/film_length_distribution.png")
    
    # Plot B: Boxplot of Replacement Costs by Rental Duration
    plt.figure(figsize=(10, 5))
    sns.boxplot(x='rental_duration', y='replacement_cost', data=df_films, palette='Set2')
    plt.title('Replacement Cost Distribution grouped by Rental Duration', fontsize=14, pad=15)
    plt.xlabel('Rental Duration (Days)', fontsize=11)
    plt.ylabel('Replacement Cost ($)', fontsize=11)
    plt.tight_layout()
    plt.savefig('exports/plots/replacement_cost_boxplot.png', dpi=300)
    plt.close()
    print("[PLOT SAVED] Cost boxplot -> exports/plots/replacement_cost_boxplot.png")
    
    print("\n" + "=" * 70)
    print("         DATA EXPLORATION CHECKS COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    run_data_exploration()