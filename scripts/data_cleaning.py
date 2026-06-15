"""
Bluestock Mutual Fund Capstone

Author: Sagar

Description:
This script is part of the ETL pipeline.
"""

import pandas as pd
from pathlib import Path

RAW = Path("../data/raw")
PROCESSED = Path("../data/processed")

PROCESSED.mkdir(exist_ok=True)

print("="*50)
print("STARTING DATA CLEANING")
print("="*50)

# NAV HISTORY
nav = pd.read_csv(RAW / "02_nav_history.csv")

nav["date"] = pd.to_datetime(
    nav["date"],
    errors="coerce"
)

nav = nav.sort_values(
    ["amfi_code", "date"]
)

nav = nav.drop_duplicates()

nav = nav[nav["nav"] > 0]

nav.to_csv(
    PROCESSED / "nav_history_clean.csv",
    index=False
)

print("✓ NAV history cleaned")

# INVESTOR TRANSACTIONS
txn = pd.read_csv(
    RAW / "08_investor_transactions.csv"
)

txn["transaction_type"] = (
    txn["transaction_type"]
    .astype(str)
    .str.strip()
    .str.title()
)

txn = txn[
    txn["amount_inr"] > 0
]

txn.to_csv(
    PROCESSED / "investor_transactions_clean.csv",
    index=False
)

print("✓ Investor transactions cleaned")

# PERFORMANCE DATA
perf = pd.read_csv(
    RAW / "07_scheme_performance.csv"
)

perf.to_csv(
    PROCESSED / "scheme_performance_clean.csv",
    index=False
)

print("✓ Scheme performance cleaned")

print("\nALL CLEANING COMPLETED SUCCESSFULLY")