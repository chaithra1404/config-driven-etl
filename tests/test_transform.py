import pandas as pd
import pytest
from src.transform import apply_transformations


def test_transform_valid_columns():
    df = pd.DataFrame({
        "name": ["A", "B"],
        "age": [20, 30],
        "city": ["BLR", "HYD"]
    })

    config = {
        "keep_columns": ["name", "age"]
    }

    result = apply_transformations(df, config)

    assert list(result.columns) == ["name", "age"]
    assert result.shape == (2, 2)


def test_transform_single_column():
    df = pd.DataFrame({
        "name": ["A", "B"],
        "age": [20, 30]
    })

    config = {
        "keep_columns": ["name"]
    }

    result = apply_transformations(df, config)

    assert list(result.columns) == ["name"]


def test_transform_missing_column():
    df = pd.DataFrame({
        "name": ["A", "B"]
    })

    config = {
        "keep_columns": ["age"]
    }

    with pytest.raises(KeyError):
        apply_transformations(df, config)
