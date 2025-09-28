"""
AutoPy - JSON to YAML Converter
Author: Mohamed Solaiman
Description: Converts a JSON file to YAML format. Outputs to stdout
or writes to a specified target file.
"""


import json
import os
import sys
import yaml


def load_json(filepath):
    """Load and parse a JSON file, returning its contents."""
    if not os.path.exists(filepath):
        print(f"[AutoPy] Error: {filepath} not found.")
        sys.exit(1)
    with open(filepath, "r") as f:
        return json.load(f)


def convert_to_yaml(data):
    """Convert a Python dictionary to a YAML string."""
    return yaml.dump(data, default_flow_style=False)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("[AutoPy] Usage: python json2yaml.py <source.json> [target.yaml]")
        sys.exit(1)

    source_path = sys.argv[1]
    json_data = load_json(source_path)
    yaml_output = convert_to_yaml(json_data)

    if len(sys.argv) < 3:
        # No target file — print to stdout
        print(yaml_output)
    else:
        target_path = sys.argv[2]
        if os.path.exists(target_path):
            print(f"[AutoPy] Error: {target_path} already exists.")
            sys.exit(1)
        with open(target_path, "w") as out:
            out.write(yaml_output)
        print(f"[AutoPy] YAML written to {target_path}")
