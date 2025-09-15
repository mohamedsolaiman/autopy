"""
AutoPy - Duplicate File Finder
Author: Mohamed Solaiman
Description: Finds duplicate files in a given directory by comparing
file sizes and SHA-256 hashes. Built while learning Python automation.
"""


import os
import hashlib


def display_dupes(duplicate_list):
    """Print all discovered duplicate files."""
    if len(duplicate_list) == 0:
        print('[AutoPy] No duplicate files found.')
        return
    print('[AutoPy] Duplicate files detected:')
    for fname in duplicate_list:
        print(f'  - {fname}')


def list_directory_contents(target_dir):
    """Print every file in the specified directory."""
    for fname in os.listdir(target_dir):
        print(fname)


def compute_file_hash(filepath):
    """Return the SHA-256 hex digest of a file's contents."""
    sha = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while True:
            chunk = f.read(sha.block_size)
            if not chunk:
                break
            sha.update(chunk)
    return sha.hexdigest()


def gather_hashes_for_size(target_size, size_lookup, root_dir):
    """Compute hashes for all files matching a given size."""
    matched_names = [name for name, sz in size_lookup.items() if sz == target_size]
    hash_results = [compute_file_hash(os.path.join(root_dir, name)) for name in matched_names]
    return hash_results


if __name__ == "__main__":
    try:
        target_directory = input('[AutoPy] Enter the absolute path of the folder to scan: ')
        size_registry = {}
        found_dupes = []

        all_items = os.listdir(target_directory)
        for item_name in all_items:
            if os.path.isdir(os.path.join(target_directory, item_name)):
                continue

            item_path = os.path.join(target_directory, item_name)
            item_size = os.path.getsize(item_path)

            if item_size in size_registry.values():
                # Potential duplicate — verify with hash comparison
                existing_hashes = gather_hashes_for_size(item_size, size_registry, target_directory)
                current_hash = compute_file_hash(item_path)

                if current_hash in existing_hashes:
                    found_dupes.append(item_name)
            else:
                size_registry[item_name] = item_size

        display_dupes(found_dupes)
    except Exception as err:
        print(f'[AutoPy] Error: {err}')
