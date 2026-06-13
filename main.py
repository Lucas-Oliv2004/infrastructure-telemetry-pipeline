import sys
import time
from src.ingest import run_bronze_pipeline
from src.transform import transform_bronze_to_silver
from src.load import run_gold_pipeline

def run_complete_pipeline():
    start_time = time.time()
    
    print("=========================================================")
    print("  STARTING INFRASTRUCTURE TELEMETRY PIPELINE EXECUTION   ")
    print("=========================================================")
    
    try:
        run_bronze_pipeline()
        print("-" * 50)
        
        transform_bronze_to_silver()
        print("-" * 50)
        
        run_gold_pipeline()
        
        execution_time = round(time.time() - start_time, 2)
        print("=========================================================")
        print(f"  PIPELINE EXECUTED SUCCESSFULLY IN {execution_time} SECONDS!")
        print("=========================================================")
        
    except Exception as e:
        print(f"\n[CRITICAL FAILURE] Pipeline execution aborted: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    run_complete_pipeline()