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

git add .
git commit -m "Completed Day 1 - Project setup and data ingestion"
git push