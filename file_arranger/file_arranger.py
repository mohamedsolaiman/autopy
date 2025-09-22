"""
AutoPy - File Arranger
Author: Mohamed Solaiman
Description: Automatically organizes files in the current directory
into categorized folders based on file extensions.
Built while studying Google IT Automation with Python certificate.
"""


import os
from pathlib import Path


# Category mapping for file organization
CATEGORY_MAP = {

    "Webpages": [".html5", ".html", ".htm", ".xhtml", ".aspx", ".php"],

    "Images": [".jpg", ".jpeg", ".png", ".tiff", ".gif", ".bmp", ".bpg", ".svg",
               ".heif", ".psd"],

    "Videos": [".avi", ".mp4", ".flv", ".mkv", ".wmv", ".mov", ".webm", ".vob",
               ".3gp", ".mpeg", ".mpg", ".qt"],

    "Documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".epub",
                  ".opus", ".txt", ".in", ".out", ".xml"],

    "Archives": [".rar", ".zip", ".7z"],

    "Audio": [".mp3", ".aac", ".ogg", ".m4a", ".wav", ".aa", ".dvf", ".m4b",
              ".m4p", ".msv", ".oga", ".raw", ".vox"]

}

# Build a flat lookup: extension -> folder name
EXT_TO_FOLDER = {ext: folder
                 for folder, ext_list in CATEGORY_MAP.items()
                 for ext in ext_list}


def tidy_up_directory():
    """
    Scan the current working directory and move each file into
    its matching category folder. Unclassified files go into 'Others'.
    """
    for entry in os.scandir():
        if entry.is_dir():
            continue

        src_path = Path(entry)
        file_ext = src_path.suffix.lower()

        if file_ext in EXT_TO_FOLDER:
            dest_folder = Path(EXT_TO_FOLDER[file_ext])
            dest_folder.mkdir(exist_ok=True)
            src_path.rename(dest_folder.joinpath(src_path))
        else:
            misc_folder = Path('Others')
            misc_folder.mkdir(exist_ok=True)
            src_path.rename(misc_folder.joinpath(src_path))

        # Clean up any empty directories left behind
        for item in os.scandir():
            try:
                os.rmdir(item)
            except Exception:
                pass


if __name__ == "__main__":
    print("[AutoPy] Organizing files in current directory...")
    tidy_up_directory()
    print("[AutoPy] Done! Files have been sorted into folders.")
