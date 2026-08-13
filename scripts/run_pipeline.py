"""
Master execution script for the Bluestock Mutual Fund Analytics project.

Runs the main data pipeline steps in sequence.
"""

import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def run_script(script_name: str) -> None:
    """Run a Python script from the scripts directory."""

    script_path = Path(__file__).resolve().parent / script_name

    print(f"\nRunning: {script_name}")

    subprocess.run(
        [sys.executable, str(script_path)],
        check=True
    )


def main() -> None:
    """Run the complete project pipeline."""

    run_script("data_ingestion.py")
    run_script("clean_data.py")
    run_script("load_data.py")

    print("\n================================")
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("================================")


if __name__ == "__main__":
    main()