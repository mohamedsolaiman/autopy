"""
AutoPy - HTML to PDF Converter
Author: Mohamed Solaiman
Description: Converts a webpage URL to a PDF document using pdfkit.
Useful for saving web articles or documentation for offline reading.
"""


import pdfkit


def convert_webpage_to_pdf():
    """Prompt for a URL and save it as a PDF."""
    page_url = input('[AutoPy] Enter the URL to convert to PDF: ')
    output_name = input('[AutoPy] Enter the output filename (without .pdf): ')
    pdfkit.from_url(page_url, output_name + '.pdf')
    print(f'[AutoPy] Saved as {output_name}.pdf')


if __name__ == "__main__":
    convert_webpage_to_pdf()
