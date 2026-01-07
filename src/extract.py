# src/extract.py
import pandas as pd
from pathlib import Path


def read_csv(file_path: str) -> pd.DataFrame:
    """
    Read CSV file and return a DataFrame.
    Raises:
        FileNotFoundError: if file does not exist
        ValueError: if file is empty
    """

    path = Path(file_path)

    # 1️⃣ File not found
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # 2️⃣ File exists but empty
    if path.stat().st_size == 0:
        raise ValueError("CSV file is empty")

    # 3️⃣ Read CSV
    df = pd.read_csv(path)

    return df
