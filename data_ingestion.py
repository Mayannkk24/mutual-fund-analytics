import pandas as pd
import os

folder_path = "data/raw"

print("\nReading all CSV files...\n")

for file in os.listdir(folder_path):

    if file.endswith(".csv"):

        file_path = os.path.join(folder_path, file)

        df = pd.read_csv(file_path)

        print("=" * 60)
        print("FILE:", file)
        print("=" * 60)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\n")