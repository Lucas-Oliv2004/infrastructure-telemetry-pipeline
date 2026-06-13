import os
import duckdb

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PARQUET_PATH = os.path.normpath(os.path.join(BASE_DIR, "..", "data", "gold", "fact_telemetry.parquet"))

print("\n==== TESTING DUCKDB SQL QUERY ON GOLD LAYER ====")
print(f"[INFO] Reading from: {PARQUET_PATH}")

query = f"""
    SELECT 
        server_id, 
        cpu_status, 
        COUNT(*) as total_events,
        ROUND(AVG(cpu_usage_percent), 2) as avg_cpu_usage
    FROM '{PARQUET_PATH}' 
    GROUP BY ALL
    ORDER BY total_events DESC;
"""

try:
    df = duckdb.query(query).to_df()
    if df.empty:
        print("[WARNING] Query executed successfully, but returned 0 rows. Is the Parquet file populated?")
    else:
        print(df)
except Exception as e:
    print(f"[ERROR] Failed to execute DuckDB query: {e}")

print("================================================")