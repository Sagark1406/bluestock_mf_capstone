"""
Bluestock Mutual Fund Capstone

Author: Sagar

Description:
This script is part of the ETL pipeline.
"""

import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

RAW = Path("../data/raw")
PROCESSED = Path("../data/processed")
DB = "../data/db/bluestock_mf.db"

engine = create_engine(f"sqlite:///{DB}")

print("Loading dim_fund...")

fund = pd.read_csv(
    RAW / "01_fund_master.csv"
)

fund.to_sql(
    "dim_fund",
    engine,
    if_exists="replace",
    index=False
)

print("Loading fact_nav...")

nav = pd.read_csv(
    PROCESSED / "nav_history_clean.csv"
)

nav.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

print("Loading fact_transactions...")

txn = pd.read_csv(
    PROCESSED / "investor_transactions_clean.csv"
)

txn.to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

print("Loading fact_performance...")

perf = pd.read_csv(
    PROCESSED / "scheme_performance_clean.csv"
)

perf.to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("\nDatabase Created Successfully!")