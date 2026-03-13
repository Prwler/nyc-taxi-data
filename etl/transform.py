import pandas as pd


def transform_trips(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans and transforms raw NYC taxi trip data into
    an analytics-ready df
    """
    #Selecting Required Columns
    columns_needed = [
        "tpep_pickup_datetime",
        "tpep_dropoff_datetime",
        "passenger_count",
        "trip_distance",
        "fare_amount",
        "tip_amount",
        "total_amount",
        "PULocationID",
        "DOLocationID",
    ]

    df = df[columns_needed].copy()

    #Rename Columns
    df.rename(
        columns={
            "tpep_pickup_datetime": "pickup_datetime",
            "tpep_dropoff_datetime": "dropoff_datetime",
            "PULocationID": "pickup_zone_id",
            "DOLocationID": "dropoff_zone_id",
        },
        inplace=True,
    )

    #Type Enforcement
    # Convert timestamps
    df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"], errors="coerce")
    df["dropoff_datetime"] = pd.to_datetime(df["dropoff_datetime"], errors="coerce")

    # Convert numeric fields safely
    numeric_columns = [
        "passenger_count",
        "trip_distance",
        "fare_amount",
        "tip_amount",
        "total_amount",
        "pickup_zone_id",
        "dropoff_zone_id",
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Cast integer columns
    df["passenger_count"] = df["passenger_count"].astype("Int64")
    df["pickup_zone_id"] = df["pickup_zone_id"].astype("Int64")
    df["dropoff_zone_id"] = df["dropoff_zone_id"].astype("Int64")

    #Data Quality
    # Drop rows with missing required values
    df = df.dropna(
        subset=[
            "pickup_datetime",
            "dropoff_datetime",
            "pickup_zone_id",
            "dropoff_zone_id",
        ]
    )

    # Logical validations
    df = df[df["dropoff_datetime"] >= df["pickup_datetime"]]
    df = df[df["trip_distance"] > 0]
    df = df[df["total_amount"] > 0]
    df = df[df["passenger_count"] > 0]

    #Final Cleanup
    # Convert pandas nullable integers to standard int
    df["passenger_count"] = df["passenger_count"].astype(int)
    df["pickup_zone_id"] = df["pickup_zone_id"].astype(int)
    df["dropoff_zone_id"] = df["dropoff_zone_id"].astype(int)

    return df
