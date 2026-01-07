import pandas as pd
from pathlib import Path

def save_csv(df: pd.DataFrame, output_path: str) -> None:
    """
    Save DataFrame to CSV file.

    Raises:
        ValueError: if DataFrame is empty
    """
    if df.empty:
        raise ValueError("Cannot save empty DataFrame")

    path = Path(output_path)

    # create folder if not exists
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False)
