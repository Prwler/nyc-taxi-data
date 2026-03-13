import pandas as pd

df = pd.read_parquet("data/raw/yellow_tripdata_2024-01.parquet")

print("Rows, Columns:", df.shape)
print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nSample:")
print(df.head())
