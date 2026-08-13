"""
Load processed mutual fund datasets into a SQLite database.
"""

from pathlib import Path
import sqlite3
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_PATH = PROJECT_ROOT / "mutual_fund.db"


TABLE_MAPPING = {
    "01_fund_master.csv": "dim_fund",
    "02_nav_history.csv": "fact_nav",
    "07_scheme_performance.csv": "fact_performance",
    "08_investor_transactions.csv": "fact_investor",
}


def load_data() -> None:
    """Load selected processed datasets into SQLite."""

    conn = sqlite3.connect(DATABASE_PATH)

    try:
        for filename, table_name in TABLE_MAPPING.items():

            file_path = PROCESSED_DIR / filename

            if not file_path.exists():
                raise FileNotFoundError(
                    f"Processed file not found: {file_path}"
                )

            df = pd.read_csv(file_path)

            df.to_sql(
                table_name,
                conn,
                if_exists="replace",
                index=False
            )

    finally:
        conn.close()


def main() -> None:
    """Run the database loading process."""

    load_data()
    print("SQLite database loaded successfully.")


if __name__ == "__main__":
    main()