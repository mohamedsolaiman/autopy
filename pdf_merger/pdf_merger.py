"""
AutoPy - PDF Merger
Author: Mohamed Solaiman
Description: Merges multiple PDF files into a single document.
Supports both command-line arguments and interactive file selection.
Built while learning PDF manipulation with PyPDF2.
"""

import sys
import os

try:
    from PyPDF2 import PdfReader, PdfWriter
except ImportError:
    print("[AutoPy] Error: PyPDF2 is required. Run: pip install PyPDF2")
    sys.exit(1)


def merge_pdf_files(pdf_paths, output_name="merged_output.pdf"):
    """
    Merge multiple PDF files into one.

    Args:
        pdf_paths: List of paths to PDF files to merge.
        output_name: Filename for the merged output.
    """
    if len(pdf_paths) < 2:
        print("[AutoPy] Need at least 2 PDF files to merge.")
        return

    writer = PdfWriter()

    for pdf_path in pdf_paths:
        if not os.path.exists(pdf_path):
            print(f"[AutoPy] Warning: {pdf_path} not found. Skipping.")
            continue

        try:
            reader = PdfReader(pdf_path)
            page_count = len(reader.pages)
            print(f"[AutoPy] Adding {page_count} page(s) from {os.path.basename(pdf_path)}")
            for page in reader.pages:
                writer.add_page(page)
        except Exception as err:
            print(f"[AutoPy] Error reading {pdf_path}: {err}")
            continue

    with open(output_name, "wb") as out_file:
        writer.write(out_file)

    print(f"[AutoPy] Merged PDF saved as: {output_name}")


def interactive_mode():
    """Prompt user to enter PDF file paths one at a time."""
    print("[AutoPy] PDF Merger - Interactive Mode")
    print("[AutoPy] Enter PDF file paths one by one. Type 'done' when finished.")

    files = []
    while True:
        path = input(f"[AutoPy] File {len(files) + 1} (or 'done'): ").strip()
        if path.lower() == 'done':
            break
        if os.path.exists(path) and path.lower().endswith('.pdf'):
            files.append(path)
        else:
            print(f"[AutoPy] Invalid path or not a PDF. Try again.")

    if files:
        out_name = input("[AutoPy] Output filename (default: merged_output.pdf): ").strip()
        if not out_name:
            out_name = "merged_output.pdf"
        if not out_name.endswith('.pdf'):
            out_name += '.pdf'
        merge_pdf_files(files, out_name)
    else:
        print("[AutoPy] No files provided.")


if __name__ == "__main__":
    if len(sys.argv) >= 3:
        # Command-line mode: all args are PDF paths
        pdf_files = sys.argv[1:]
        merge_pdf_files(pdf_files)
    else:
        # Interactive mode
        interactive_mode()
