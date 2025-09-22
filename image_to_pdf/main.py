"""
AutoPy - Image to PDF Converter
Author: Mohamed Solaiman
Description: Converts a folder of images into a single PDF document.
Each image becomes one page. Built while learning PDF generation.
"""


import os
from fpdf import FPDF


def images_to_pdf(image_dir="images/", output_file="converted.pdf"):
    """
    Convert all images in a directory to a multi-page PDF.

    Args:
        image_dir: Directory containing image files.
        output_file: Name of the output PDF file.
    """
    img_files = os.listdir(image_dir)
    print(f'[AutoPy] Found {len(img_files)} image(s) to convert.')

    pdf_doc = FPDF()
    for img_name in sorted(img_files):
        pdf_doc.add_page()
        pdf_doc.image(os.path.join(image_dir, img_name))
        print(f'  [AutoPy] Added: {img_name}')

    pdf_doc.output(output_file, 'F')
    print(f'[AutoPy] PDF saved as {output_file}')


if __name__ == '__main__':
    images_to_pdf()
