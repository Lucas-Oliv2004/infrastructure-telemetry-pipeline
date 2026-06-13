import json
import time
import random
import os

def generate_server_metrics(num_servers=5):
    regions = ['us-east-1', 'us-west-2', 'eu-west-1']
    instance_types = ['t3.medium', 'm5.large', 'c5.xlarge']
    telemetry_payload = []
    current_timestamp = int(time.time())

    for i in range(1, num_servers + 1):
        server_id = f"srv-{i:03d}"

        if server_id == "srv-003":
            cpu_usage = round(random.uniform(85.0, 98.0), 2)
            memory_usage = round(random.uniform(80.0, 95.0), 2)
        else:
            cpu_usage = round(random.uniform(12.0, 78.0), 2)
            memory_usage = round(random.uniform(35.0, 70.0), 2)

        disk_ops = random.randint(150, 4500)

        server_data = {
            "server_id": server_id,
            "hostname": f"prod-app-{server_id}.internal",
            "ip_address": f"10.0.1.{10 + i}",
            "infrastructure": {
                "region": regions[i % len(regions)],
                "instance_type": instance_types[i % len(instance_types)],
                "os": "Ubuntu 22.04 LTS"
            },
            "collected_at_unix": current_timestamp,
            "metrics": {
                "cpu_usage_percent": cpu_usage,
                "memory_usage_percent": memory_usage,
                "disk_read_ops_per_sec": disk_ops
            }
        }
        telemetry_payload.append(server_data)

    return telemetry_payload

def run_bronze_pipeline():
    print("[BRONZE] Starting server telemetry collection...")
    raw_data = generate_server_metrics(num_servers=5)

    timestamp_str = int(time.time())
    output_path = f"data/bronze/telemetry_{timestamp_str}.json"

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(raw_data, f, indent=4, ensure_ascii=False)

    print(f"[BRONZE] Success! Stored at: {output_path}")
    return output_path

if __name__ == "__main__":
    run_bronze_pipeline()