"""
AutoPy - URL Shortener
Author: Mohamed Solaiman
Description: Shortens one or more URLs using the TinyURL service.
Pass URLs as command-line arguments for quick shortening.
"""


import pyshorteners
import sys


def shorten_link(long_url):
    """Return a shortened version of the given URL via TinyURL."""
    shortener = pyshorteners.Shortener()
    return shortener.tinyurl.short(long_url)


def main():
    """Shorten all URLs passed as command-line arguments."""
    if len(sys.argv) < 2:
        print("[AutoPy] Usage: python url.py <url1> [url2] [url3] ...")
        sys.exit(1)

    for original_url in sys.argv[1:]:
        short = shorten_link(original_url)
        print(f"[AutoPy] {original_url} -> {short}")


if __name__ == '__main__':
    main()
