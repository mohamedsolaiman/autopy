"""
AutoPy - PDF Watermark Adder
Author: Mohamed Solaiman
Description: Adds a diagonal text watermark to every page of a PDF
document. Uses ReportLab to create the watermark and PyPDF2 to merge.
"""


from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter


def create_watermark_pdf(watermark_text):
    """Generate a single-page PDF with diagonal watermark text."""
    wm_canvas = canvas.Canvas("watermark.pdf", pagesize=A4)
    wm_canvas.translate(inch, inch)
    wm_canvas.setFillColor(colors.grey, alpha=0.6)
    wm_canvas.setFont("Helvetica", 50)
    wm_canvas.rotate(45)
    wm_canvas.drawCentredString(400, 100, watermark_text)
    wm_canvas.save()
    print("[AutoPy] Watermark template created.")


def stamp_pdf(source_pdf_path):
    """Overlay the watermark on every page of the source PDF."""
    watermark_path = 'watermark.pdf'
    output_path = "watermarked_output.pdf"

    with open(source_pdf_path, "rb") as src_file, \
            open(watermark_path, "rb") as wm_file:
        source_pdf = PdfReader(src_file)
        watermark_pdf = PdfReader(wm_file)
        watermark_page = watermark_pdf.pages[0]

        writer = PdfWriter()

        for page_idx in range(len(source_pdf.pages)):
            current_page = source_pdf.pages[page_idx]
            current_page.merge_page(watermark_page)
            writer.add_page(current_page)

        with open(output_path, "wb") as out_file:
            writer.write(out_file)

    print(f"[AutoPy] Watermarked PDF saved as {output_path}")


if __name__ == "__main__":
    print("[AutoPy] PDF Watermark Adder")
    stamp_text = input("[AutoPy] Enter watermark text: ")
    pdf_source = input("[AutoPy] Enter the PDF filename to watermark: ")

    create_watermark_pdf(stamp_text)
    stamp_pdf(pdf_source)
