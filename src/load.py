import os
import duckdb

def run_gold_pipeline():
    os.makedirs("data/gold", exist_ok=True)

    db_path = "data/gold/infra_analytics.duckdb"
    conn = duckdb.connect(db_path)

    print("[GOLD] Populating dimensional tables from Silver layer...")

    conn.execute("DROP TABLE IF EXISTS fact_telemetry;")
    conn.execute("DROP TABLE IF EXISTS dim_servers;")
    conn.execute("DROP TABLE IF EXISTS dim_time;")

    conn.execute("""
        CREATE TABLE fact_telemetry AS 
        SELECT * FROM read_parquet('data/silver/*.parquet');
    """)

    conn.execute("""
        CREATE TABLE dim_servers AS 
        SELECT DISTINCT server_id, hostname, region, instance_type, os_version 
        FROM fact_telemetry;
    """)

    conn.execute("""
        CREATE TABLE dim_time AS 
        SELECT DISTINCT 
            strftime(timestamp_utc, '%Y%m%d%H%M%S') as time_id,
            timestamp_utc,
            year(timestamp_utc) as year,
            month(timestamp_utc) as month,
            day(timestamp_utc) as day
        FROM fact_telemetry;
    """)

    total_fact = conn.execute("SELECT COUNT(*) FROM fact_telemetry;").fetchone()[0]
    print(f"[GOLD] Total records in Fact Table: {total_fact}")

    conn.execute("COPY dim_servers TO 'data/gold/dim_servers.parquet' (FORMAT PARQUET);")
    conn.execute("COPY dim_time TO 'data/gold/dim_time.parquet' (FORMAT PARQUET);")
    conn.execute("COPY fact_telemetry TO 'data/gold/fact_telemetry.parquet' (FORMAT PARQUET);")

    conn.close()
    return db_path

if __name__ == "__main__":
    run_gold_pipeline()