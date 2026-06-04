# Data Quality Summary

## Dataset Review

### 01_fund_master.csv
- No major issues observed.

### 02_nav_history.csv
- Date field requires datetime conversion.
- NAV values must be validated > 0.

### 07_scheme_performance.csv
- Expense ratio should be checked between 0.1% and 2.5%.

### 08_investor_transactions.csv
- Validate transaction_type.
- Validate KYC status values.
- Validate amount > 0.

## Conclusion

Datasets are largely clean and suitable for analysis.
Minor preprocessing required before SQLite loading.