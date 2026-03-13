import pandas as pd
from pathlib import Path


def extract_parquet(file_path: str) -> pd.DataFrame:
    """
    Extracts raw trip data from a Parquet file.

    Parameters:
        file_path (str): Path to the Parquet file.

    Returns:
        pd.DataFrame: Raw trip data.
    """

    file = Path(file_path)

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        df = pd.read_parquet(file)
        return df

    except Exception as e:
        raise RuntimeError(f"Error reading parquet file: {e}")
