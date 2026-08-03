import pandas as pd
import os
nav_df = pd.read_csv("data/raw/02_nav_history.csv")
print(nav_df.head())
print(nav_df.dtypes)
nav_df["date"] = pd.to_datetime(nav_df["date"])
print(nav_df.dtypes)
nav_df = nav_df.sort_values(by=["amfi_code", "date"])
print(nav_df.duplicated().sum())
nav_df = nav_df.drop_duplicates()
print(nav_df.duplicated().sum())
print(nav_df.isnull().sum())
nav_df["nav"] = nav_df["nav"].ffill()
print(nav_df.isnull().sum())

print(nav_df[nav_df["nav"] <= 0])
nav_df = nav_df[nav_df["nav"] > 0]
nav_df.to_csv(
    "data/processed/02_nav_history.csv",
    index=False
)
txn_df = pd.read_csv("data/raw/08_investor_transactions.csv")
print(txn_df.head()) 
txn_df["transaction_date"] = pd.to_datetime(txn_df["transaction_date"])
print(txn_df.dtypes)
print(txn_df.duplicated().sum())
txn_df = txn_df.drop_duplicates()
print(txn_df.duplicated().sum())
print(txn_df["transaction_type"].unique())

print(txn_df.columns.tolist())
txn_df["transaction_type"] = txn_df["transaction_type"].str.upper()
print(txn_df["transaction_type"].unique())
print(txn_df.columns)
print(txn_df["transaction_type"].unique())
print(txn_df["transaction_type"].unique())


print(txn_df[txn_df["amount_inr"] <= 0])

txn_df = txn_df[txn_df["amount_inr"] > 0]


print(txn_df["kyc_status"].unique())
txn_df.to_csv(
    "data/processed/08_investor_transactions.csv",
    index=False
)
print("Investor Transactions cleaned successfully")

perf_df = pd.read_csv("data/raw/07_scheme_performance.csv")

print(perf_df.head())
print(perf_df.columns)
print(perf_df.dtypes)
print("\nColumns in Scheme Performance:")
print(perf_df.columns.tolist())
return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "expense_ratio_pct"
]

for col in return_cols:
    perf_df[col] = pd.to_numeric(perf_df[col], errors="coerce")

print("\nMissing values after numeric conversion:")
print(perf_df[return_cols].isnull().sum())
print("\nExpense Ratio outside range:")

print(
    perf_df[
        (perf_df["expense_ratio_pct"] < 0.1) |
        (perf_df["expense_ratio_pct"] > 2.5)
    ]
)
print("\nNegative AUM")

print(
    perf_df[
        perf_df["aum_crore"] <= 0
    ]
)
perf_df.to_csv(
    "data/processed/07_scheme_performance.csv",
    index=False
)

print("Scheme Performance cleaned successfully")






