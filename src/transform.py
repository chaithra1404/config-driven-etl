import pandas as pd


def apply_transformations(df: pd.DataFrame, config: dict) -> pd.DataFrame:
    """
    Apply column selection, renaming, and filtering based on config.
    """

    # 1️⃣ Keep selected columns
    keep_cols = config.get("keep_columns")
    if keep_cols:
        df = df[keep_cols]

    # 2️⃣ Rename columns
    rename_map = config.get("rename_columns")
    if rename_map:
        df = df.rename(columns=rename_map)

    # 3️⃣ Apply filters
    filters = config.get("filters")
    if filters:
        for column, condition in filters.items():
            operator = condition["operator"]
            value = condition["value"]

            if operator == ">":
                df = df[df[column] > value]
            elif operator == "<":
                df = df[df[column] < value]
            elif operator == "==":
                df = df[df[column] == value]
            else:
                raise ValueError(f"Unsupported operator: {operator}")

    return df
