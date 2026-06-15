"""
Master Execution Script
Runs all ETL processes.
"""

import os

print("Running ETL Pipeline...")
os.system("python scripts/etl_pipeline.py")

print("Running Data Cleaning...")
os.system("python scripts/data_cleaning.py")

print("Loading SQLite Database...")
os.system("python scripts/sqlite_loader.py")

print("Pipeline Completed Successfully")