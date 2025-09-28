"""
AutoPy - Links Extractor
Author: Mohamed Solaiman
Description: Extracts all URLs from a text file using regex patterns
and exports them to a new file. Useful for pulling links from logs,
emails, or scraped content.
"""


import re
import sys


def extract_urls_from_file(filepath):
    """Read a text file, extract URLs, and save them to a new file."""
    text_content = read_source_file(filepath)
    found_urls = find_urls(text_content)
    save_urls(found_urls, filepath)
    print(f"[AutoPy] Found {len(found_urls)} URL(s) in {filepath}")


def read_source_file(filepath):
    """Read and return the full text content of a file."""
    with open(filepath) as f:
        return f.read()


def find_urls(text):
    """
    Extract all URLs from text using a regex pattern.
    Matches http, https, and ftp URLs.
    """
    url_pattern = r"(?:(?:https?|ftp):\/\/)?[\w/\-?=%.]+\.[\w/\-?=%.]+"
    return re.findall(url_pattern, text)


def save_urls(url_list, original_path):
    """Write the extracted URLs to a companion file."""
    output_path = original_path.replace(".txt", "_links.txt")
    with open(output_path, "w") as f:
        f.write("\n".join(url_list))
    print(f"[AutoPy] URLs saved to {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("[AutoPy] Usage: python links_extractor.py <text_file>")
        sys.exit(1)
    extract_urls_from_file(sys.argv[1])
