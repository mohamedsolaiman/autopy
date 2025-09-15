"""
AutoPy - PDF Text Extractor
Author: Mohamed Solaiman
Description: Extracts text content from a PDF file using PyPDF2.
Part of my Python automation toolkit built during Google IT Automation cert.
"""


import PyPDF2
import sys


def pull_text_from_pdf(pdf_path):
    """
    Open a PDF file and extract text from every page.

    Args:
        pdf_path: Path to the PDF file.
    """
    with open(pdf_path, 'rb') as pdf_handle:
        reader = PyPDF2.PdfReader(pdf_handle)
        total_pages = len(reader.pages)
        print(f"[AutoPy] PDF has {total_pages} page(s).")

        for page_num in range(total_pages):
            page = reader.pages[page_num]
            extracted = page.extract_text()
            print(f"\n--- Page {page_num + 1} ---")
            print(extracted)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("[AutoPy] Usage: python extract_text_from_pdf.py <file.pdf>")
        sys.exit(1)
    target_pdf = sys.argv[1]
    pull_text_from_pdf(target_pdf)
