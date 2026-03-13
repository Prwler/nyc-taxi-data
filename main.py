from etl.extract import extract_parquet
from etl.transform import transform_trips
from etl.load import truncate_table, load_dataframe


RAW_FILE_PATH = "data/raw/yellow_tripdata_2024-01.parquet"
TARGET_TABLE = "fact_trips"


def run_pipeline():
    print("Starting NYC Taxi ETL Pipeline...\n")

    #Extract
    print("Step 1: Extracting raw data...")
    raw_df = extract_parquet(RAW_FILE_PATH)
    print(f"Extracted {len(raw_df)} rows.\n")

    #Transform
    print("Step 2: Transforming data...")
    cleaned_df = transform_trips(raw_df)
    print(f"Cleaned dataset has {len(cleaned_df)} rows.\n")

    #Load
    print("Step 3: Loading into PostgreSQL...")
    truncate_table(TARGET_TABLE)
    load_dataframe(cleaned_df, TARGET_TABLE)

    print("\n✅ Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()
