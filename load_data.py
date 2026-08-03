import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("mutual_fund.db")

print("Connected Successfully!")
fund_df = pd.read_csv("data/processed/01_fund_master.csv")

fund_df.to_sql(
    "dim_fund",
    conn,
    if_exists="replace",
    index=False
)

print("dim_fund Loaded")
import sqlite3
import pandas as pd
conn = sqlite3.connect("mutual_fund.db")
fund = pd.read_csv("data/processed/01_fund_master.csv")
fund.to_sql(
    "dim_fund",
    conn,
    if_exists="append",
    index=False
)
import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("mutual_fund.db")

# Load Fund Master
fund_df = pd.read_csv("data/processed/01_fund_master.csv")
fund_df.to_sql("dim_fund", conn, if_exists="replace", index=False)
print("✅ dim_fund Loaded")

# Load NAV History
nav_df = pd.read_csv("data/processed/02_nav_history.csv")
nav_df.to_sql("fact_nav", conn, if_exists="replace", index=False)
print("✅ fact_nav Loaded")

# Load Scheme Performance
perf_df = pd.read_csv("data/processed/07_scheme_performance.csv")
perf_df.to_sql("fact_performance", conn, if_exists="replace", index=False)
print("✅ fact_performance Loaded")

# Load Investor Transactions
txn_df = pd.read_csv("data/processed/08_investor_transactions.csv")
txn_df.to_sql("fact_investor", conn, if_exists="replace", index=False)
print("✅ fact_investor Loaded")

conn.close()

print("🎉 All data loaded successfully!")
conn = sqlite3.connect("mutual_fund.db")

conn.commit()
conn.close()

print("All data loaded successfully!")
