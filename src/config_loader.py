import json
from pathlib import Path


def load_config(config_path: str) -> dict:
    """
    Load ETL configuration from JSON file.

    Args:
        config_path (str): Path to config.json

    Returns:
        dict: Configuration dictionary
    """

    path = Path(config_path)

    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(path, "r") as file:
        config = json.load(file)

    return config
