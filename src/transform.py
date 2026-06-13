import os
import glob
import json
import pandas as pd
from datetime import datetime, timezone

def load_latest_bronze_file():
    bronze_dir = "data/bronze/*.json"
    files = glob.glob(bronze_dir)

    if not files:
        raise FileNotFoundError("[SILVER] No raw files found in the Bronze layer.")

    return max(files, key=os.path.getctime)

def transform_bronze_to_silver():
    try:
        input_path = load_latest_bronze_file()
        print(f"[SILVER] Processing file: {input_path}")

        with open(input_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)

        flattened_records = []
        for item in raw_data:
            record = {
                "server_id": item["server_id"],
                "hostname": item["hostname"],
                "ip_address": item["ip_address"],
                "region": item["infrastructure"]["region"],
                "instance_type": item["infrastructure"]["instance_type"],
                "os_version": item["infrastructure"]["os"],
                "collected_at_unix": item["collected_at_unix"],
                "cpu_usage_percent": item["metrics"]["cpu_usage_percent"],
                "memory_usage_percent": item["metrics"]["memory_usage_percent"],
                "disk_read_ops_per_sec": item["metrics"]["disk_read_ops_per_sec"]
            }
            flattened_records.append(record)

        df = pd.DataFrame(flattened_records)

        df['timestamp_utc'] = pd.to_datetime(df['collected_at_unix'], unit='s')

        bins = [0, 75.0, 90.0, 100.0]
        labels = ['NORMAL', 'WARNING', 'CRITICAL']
        df['cpu_status'] = pd.cut(df['cpu_usage_percent'], bins=bins, labels=labels, include_lowest=True)

        timestamp_str = int(datetime.now(timezone.utc).timestamp())
        output_path = f"data/silver/telemetry_cleaned_{timestamp_str}.parquet"

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_parquet(output_path, index=False)
        
        print(f"[SILVER] Success! Stored at: {output_path}")
        return output_path

    except Exception as e:
        print(f"[SILVER] [ERROR] Pipeline failure: {str(e)}")
        raise e

if __name__ == "__main__":
    transform_bronze_to_silver()