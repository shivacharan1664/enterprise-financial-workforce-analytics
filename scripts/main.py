import os
from urllib.parse import quote_plus
import pandas as pd
from sqlalchemy import create_engine

# 1. Database Configuration (Update your MySQL root password)
DB_USER = "root"
DB_PASSWORD = quote_plus("shiva123")  # Replace with your actual password
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "corporate_analytics"

# 2. File Path Configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "data", "tcs_financials.csv")

def run_pipeline():
    print("Loading TCS dataset...")
    df = pd.read_csv(CSV_PATH)
    
    # Standardize column names to lowercase with underscores
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    
    # Drop completely empty rows if any exist
    df.dropna(how="all", inplace=True)
    
    # Add derived KPI columns if not already in the CSV
    if "revenue_cr" in df.columns and "net_profit_cr" in df.columns:
        df["net_profit_margin_pct"] = round((df["net_profit_cr"] / df["revenue_cr"]) * 100, 2)
    
    if "revenue_cr" in df.columns and "headcount" in df.columns:
        # Revenue per employee in INR Lakhs (1 Crore = 100 Lakhs)
        df["rev_per_employee_lakhs"] = round((df["revenue_cr"] * 100) / df["headcount"], 2)

    print(f"Cleaned {len(df)} records. Connecting to MySQL...")
    
    # 3. Connect and Load into MySQL
    connection_str = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(connection_str)
    
    df.to_sql(
        name="tcs_performance",
        con=engine,
        if_exists="replace",  # Replaces table cleanly on re-runs
        index=False
    )
    print("Success! Data loaded into corporate_analytics.tcs_performance.")

if __name__ == "__main__":
    run_pipeline()