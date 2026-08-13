"""
Data cleaning module for the Bluestock Mutual Fund Analytics project.
"""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def clean_scheme_performance() -> pd.DataFrame:
    """Clean the scheme performance dataset."""

    file_path = PROCESSED_DIR / "07_scheme_performance.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(file_path)

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove rows with missing scheme names
    if "scheme_name" in df.columns:
        df = df.dropna(subset=["scheme_name"])

    # Convert numeric columns where available
    numeric_columns = [
        "aum_crore",
        "benchmark_3yr_pct",
        "std_dev_ann_pct",
        "expense_ratio_pct",
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Remove invalid AUM values
    if "aum_crore" in df.columns:
        df = df[df["aum_crore"] > 0]

    output_path = PROCESSED_DIR / "07_scheme_performance.csv"
    df.to_csv(output_path, index=False)

    return df


def main() -> None:
    """Run the data-cleaning process."""

    df = clean_scheme_performance()

    print(
        f"Scheme performance cleaned successfully: "
        f"{len(df)} records."
    )


if __name__ == "__main__":
    main()
    