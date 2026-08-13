import pandas as pd
import os
# Folder containing CSV files
data_folder = "data/raw"
csv_files = [file for file in os.listdir(data_folder) if file.endswith(".csv")]
print(csv_files)
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
print(fund_master.head())
print(fund_master.shape)
print(fund_master.dtypes)
print(fund_master.columns)
fund_master.info()
print(fund_master.isnull().sum())
print(fund_master.describe())
print(fund_master.duplicated().sum())

print("\n==============================")
print("READING ALL CSV FILES")
print("==============================")

for file in csv_files:

        file_path = os.path.join(data_folder, file)

        df = pd.read_csv(file_path)

        print("\n============================")
        print("File Name:", file)
        print("============================")

        print("Shape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())



        output_path = os.path.join("data/processed", file)
        df.to_csv(output_path, index=False)

"""
Data ingestion module for the Bluestock Mutual Fund Analytics project.

Reads CSV files from the raw data directory and saves them
to the processed data directory.
"""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def ingest_data() -> int:
    """Load all raw CSV files and save them to the processed directory."""

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in: {RAW_DIR}"
        )

    for file_path in csv_files:
        df = pd.read_csv(file_path)

        output_path = PROCESSED_DIR / file_path.name
        df.to_csv(output_path, index=False)

    return len(csv_files)


def main() -> None:
    """Run the data ingestion process."""

    file_count = ingest_data()
    print(f"Data ingestion completed successfully: {file_count} files processed.")


if __name__ == "__main__":
    main()