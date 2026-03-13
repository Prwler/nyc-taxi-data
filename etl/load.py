from sqlalchemy import create_engine, text
import pandas as pd
from config import DB_CONNECTION_STRING


# Create engine once
engine = create_engine(DB_CONNECTION_STRING)


def truncate_table(table_name: str):
    """
    Truncates the target table before loading new data.
    """
    with engine.connect() as conn:
        conn.execute(text(f"TRUNCATE TABLE {table_name} RESTART IDENTITY"))
        conn.commit()


def load_dataframe(df: pd.DataFrame, table_name: str, chunk_size: int = 50000):
    """
    Loads a cleaned DataFrame into PostgreSQL in batches.

    Parameters:
        df (pd.DataFrame): Cleaned DataFrame
        table_name (str): Target table
        chunk_size (int): Number of rows per insert batch
    """

    if df.empty:
        raise ValueError("DataFrame is empty. Nothing to load.")

    try:
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",   # IMPORTANT: never replace
            index=False,
            chunksize=chunk_size,
            method="multi"
        )

        print(f"Loaded {len(df)} rows into '{table_name}' successfully.")

    except Exception as e:
        raise RuntimeError(f"Error loading data into {table_name}: {e}")
