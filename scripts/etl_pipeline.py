"""
Bluestock Mutual Fund Capstone

Author: Sagar

Description:
This script is part of the ETL pipeline.
"""

from pathlib import Path
import pandas as pd

RAW_PATH = Path("../data/raw")

files = sorted(RAW_PATH.glob("*.csv"))

print("=" * 70)
print("BLUESTOCK MUTUAL FUND DATA QUALITY AUDIT")
print("=" * 70)

for file in files:

    print("\n")
    print("=" * 60)
    print(f"FILE: {file.name}")

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nFirst 5 Rows:")
    print(df.head())

print("\nAudit Completed Successfully")