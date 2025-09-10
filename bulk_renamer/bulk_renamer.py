"""
AutoPy - Bulk File Renamer
Author: Mohamed Solaiman
Description: Renames all files in a directory with a common base name
and sequential numbering. Useful for organizing photo collections,
screenshots, or downloaded files.
"""


import os
import sys


def ensure_trailing_separator(dirpath):
    """Make sure the path ends with a separator."""
    if not dirpath.endswith(os.sep):
        return dirpath + os.sep
    return dirpath


def extract_extension(filename):
    """Return the file extension (without the dot), or empty string if none."""
    parts = filename.split(".")
    if len(parts) > 1:
        return parts[-1]
    return ""


def rename_files_in_directory(dirpath, base_name):
    """Rename all files in dirpath to base_name - (N).ext."""
    dirpath = ensure_trailing_separator(dirpath)

    for idx, filename in enumerate(os.listdir(dirpath)):
        src = dirpath + filename
        ext = extract_extension(filename)
        dst = f"{dirpath}{base_name} - ({idx}).{ext}"

        os.rename(src, dst)
        print(f"[AutoPy] Renamed: {filename} -> {base_name} - ({idx}).{ext}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("[AutoPy] Usage: python bulk_renamer.py <directory_path> <new_base_name>")
        sys.exit(1)
    target_dir = sys.argv[1]
    new_name = sys.argv[2]
    print(f"[AutoPy] Renaming files in {target_dir} with base name '{new_name}'...")
    rename_files_in_directory(target_dir, new_name)
    print("[AutoPy] Done!")
