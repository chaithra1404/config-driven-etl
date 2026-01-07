import pandas as pd
import pytest
from src.load import save_csv

# ---------------------------
# Test 1: Successful save
# ---------------------------
def test_save_csv_success(tmp_path):
    df = pd.DataFrame({
        "name": ["Alice", "Bob"],
        "age": [25, 30]
    })

    output_file = tmp_path / "output.csv"

    save_csv(df, str(output_file))

    assert output_file.exists()


# ---------------------------
# Test 2: Empty DataFrame
# ---------------------------
def test_save_csv_empty_df():
    df = pd.DataFrame()

    with pytest.raises(ValueError):
        save_csv(df, "data/output.csv")
