"""
AutoPy - Empty Folder Cleaner
Author: Mohamed Solaiman
Description: Recursively scans and removes empty folders from a
specified directory tree. Handy for cleaning up project directories
or download folders.
"""


import os


def fetch_subdirectories(base_path):
    """
    Return a list of absolute paths for direct subdirectories
    within the given path (non-recursive).
    """
    return [os.path.join(base_path, entry)
            for entry in os.listdir(base_path)
            if os.path.isdir(os.path.join(base_path, entry))]


def purge_empty_folders(target_path, remove_root=True, verbose=False):
    """
    Recursively remove empty folders and subdirectories.

    Args:
        target_path: The starting directory to scan.
        remove_root: If True, also remove the root path if it ends up empty.
        verbose: If True, print progress messages.

    Returns:
        True if the target_path was removed, False otherwise.
    """
    if not os.path.isdir(target_path):
        if verbose:
            print(f"[AutoPy] {target_path} is not a directory. Skipping.")
        return False

    subdirs = fetch_subdirectories(target_path)
    for subdir in subdirs:
        purge_empty_folders(subdir, remove_root=True, verbose=verbose)

    # After processing subdirectories, check if this folder is now empty
    if not os.listdir(target_path) and remove_root:
        os.rmdir(target_path)
        if verbose:
            print(f"[AutoPy] Removed: {target_path}")
        return True

    return False


if __name__ == '__main__':
    scan_path = input("[AutoPy] Enter the directory path to clean: ")
    should_remove_root = None
    while should_remove_root is None:
        answer = input("[AutoPy] Also remove the root folder if empty? (Y/N): ").lower()
        if answer == "y":
            should_remove_root = True
        elif answer == "n":
            should_remove_root = False
        else:
            print(f"[AutoPy] Invalid input '{answer}'. Please enter Y or N.")
    purge_empty_folders(scan_path, remove_root=should_remove_root, verbose=True)
    print("[AutoPy] Cleanup complete!")
