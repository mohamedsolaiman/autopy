"""
AutoPy - ZIP File Extractor
Author: Mohamed Solaiman
Description: Extracts the contents of a ZIP archive to a user-selected
destination using a simple GUI dialog. Built while learning file I/O
and archive handling in Python.
"""


from zipfile import ZipFile
import easygui
import time


def extract_archive():
    """Prompt user to select a ZIP file and extract it to a chosen directory."""
    print("[AutoPy] Select the ZIP file to extract...")
    archive_path = easygui.fileopenbox()

    if not archive_path:
        print("[AutoPy] No file selected. Exiting.")
        return

    # Brief pause so the user sees the selection feedback
    time.sleep(1)

    with ZipFile(archive_path, 'r') as zf:
        # Show contents of the archive
        print("[AutoPy] Archive contents:")
        zf.printdir()

        print("[AutoPy] Select the destination directory for extraction...")
        dest_folder = easygui.diropenbox()

        if not dest_folder:
            print("[AutoPy] No destination selected. Exiting.")
            return

        print("[AutoPy] Extracting files...")
        time.sleep(1)
        zf.extractall(dest_folder)
        time.sleep(1)
        print("[AutoPy] Extraction complete!")


if __name__ == "__main__":
    extract_archive()
