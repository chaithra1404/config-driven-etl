# tests/test_extract.py

import pytest
import pandas as pd
from src.extract import read_csv
from pathlib import Path

# ---------------------------
# Test 1: File exists & has data
# ---------------------------
def test_read_csv_success(tmp_path):
    # Create a temporary CSV file
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("id,name,amount\n1,Alice,1500\n2,Bob,800")

    # Call the function
    df = read_csv(str(csv_file))

    # Assertions
    assert isinstance(df, pd.DataFrame)          # Should return a DataFrame
    assert df.shape[0] == 2                      # 2 rows
    assert df.shape[1] == 3                      # 3 columns
    assert list(df.columns) == ["id", "name", "amount"]

# ---------------------------
# Test 2: File does not exist
# ---------------------------
def test_read_csv_file_not_found():
    with pytest.raises(FileNotFoundError):
        read_csv("non_existent_file.csv")

# ---------------------------
# Test 3: File exists but empty
# ---------------------------
def test_read_csv_empty_file(tmp_path):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("")  # Empty CSV

    with pytest.raises(ValueError):
        read_csv(str(empty_file))
