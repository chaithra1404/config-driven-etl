import argparse

from src.extract import read_csv
from src.transform import apply_transformations
from src.load import save_csv
from src.config_loader import load_config


def main():
    parser = argparse.ArgumentParser(description="Config Driven ETL Tool")

    parser.add_argument("--input", required=True, help="Input CSV file path")
    parser.add_argument("--config", required=True, help="Config JSON file path")
    parser.add_argument("--output", required=True, help="Output CSV file path")

    args = parser.parse_args()

    # Step 1: Extract
    df = read_csv(args.input)

    # Step 2: Load config
    config = load_config(args.config)

    # Step 3: Transform
    transformed_df = apply_transformations(df, config)

    # Step 4: Load
    save_csv(transformed_df, args.output)

    print("ETL completed successfully")


if __name__ == "__main__":
    main()
