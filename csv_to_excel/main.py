"""
AutoPy - CSV to Excel Converter
Author: Mohamed Solaiman
Description: Converts CSV files to Excel (.xlsx) format.
Supports single file or batch conversion of all CSVs in a directory.
"""


import pandas as pd
import sys
import os


def convert_single_file(csv_path):
    """Convert one CSV file to Excel."""
    data_frame = pd.read_csv(csv_path)
    excel_path = csv_path[:-4] + ".xlsx"
    data_frame.to_excel(excel_path, index=None, header=True)
    print(f"[AutoPy] Converted: {csv_path} -> {excel_path}")
    del data_frame


def convert_directory(dir_path):
    """Convert all CSV files in a directory to Excel."""
    if dir_path.endswith("/"):
        dir_path = dir_path[:-1]

    output_dir = dir_path + "_excel"
    try:
        os.mkdir(output_dir)
    except Exception:
        pass

    for fname in os.listdir(dir_path):
        if fname.endswith(".csv"):
            data_frame = pd.read_csv(os.path.join(dir_path, fname))
            out_path = os.path.join(output_dir, fname[:-4] + ".xlsx")
            data_frame.to_excel(out_path, index=None, header=True)
            print(f"[AutoPy] Converted: {fname}")
            del data_frame


if __name__ == "__main__":
    cli_args = sys.argv[1:]
    if not cli_args:
        print("[AutoPy] Usage: python main.py <csv_file_or_directory>")
        sys.exit(1)

    target = cli_args[0]

    if os.path.isdir(target):
        convert_directory(target)
    elif target.endswith(".csv"):
        convert_single_file(target)
    else:
        print("[AutoPy] Error: Please provide a CSV file or directory.")
        sys.exit(1)

    print("[AutoPy] All conversions complete!")
