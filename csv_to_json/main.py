"""
AutoPy - CSV to JSON Converter
Author: Mohamed Solaiman
Description: Converts CSV files to JSON format. Supports single file
or batch conversion of all CSVs in a directory.
Built while learning data format handling in Python.
"""


import pandas as pd
import sys
import os


def convert_single_csv(csv_path):
    """Convert a single CSV file to JSON."""
    dataset = pd.read_csv(csv_path)
    json_path = csv_path[:-4] + ".json"
    dataset.to_json(json_path, orient='records')
    print(f"[AutoPy] Converted: {csv_path} -> {json_path}")
    del dataset


def convert_directory_csvs(dir_path):
    """Convert all CSV files in a directory to JSON."""
    # Normalize trailing slash
    if dir_path.endswith("/"):
        dir_path = dir_path[:-1]

    output_dir = dir_path + "_json"
    try:
        os.mkdir(output_dir)
    except Exception:
        pass

    for fname in os.listdir(dir_path):
        if fname.endswith(".csv"):
            dataset = pd.read_csv(os.path.join(dir_path, fname))
            out_path = os.path.join(output_dir, fname[:-4] + ".json")
            dataset.to_json(out_path, orient='records')
            print(f"[AutoPy] Converted: {fname} -> {fname[:-4]}.json")
            del dataset


if __name__ == "__main__":
    cli_args = sys.argv[1:]
    if not cli_args:
        print("[AutoPy] Usage: python main.py <csv_file_or_directory>")
        sys.exit(1)

    target = cli_args[0]

    if os.path.isdir(target):
        convert_directory_csvs(target)
    elif target.endswith(".csv"):
        convert_single_csv(target)
    else:
        print("[AutoPy] Error: Input must be a CSV file or directory containing CSVs.")
        sys.exit(1)

    print("[AutoPy] Conversion finished!")
