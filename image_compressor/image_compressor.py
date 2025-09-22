"""
AutoPy - Image Compressor
Author: Mohamed Solaiman
Description: Compresses image files to reduce file size using Pillow.
Opens a file dialog for selection and saves the compressed result.
Built while learning image handling with Python.
"""


from PIL import Image
from os.path import getsize
from tkinter.filedialog import askopenfilename, asksaveasfilename


def compress_image():
    """Open an image, compress it, and save the result."""
    source_path = askopenfilename(title="[AutoPy] Select image to compress")
    if not source_path:
        print("[AutoPy] No file selected. Exiting.")
        return

    img = Image.open(source_path)
    original_size = getsize(source_path)
    print(f"[AutoPy] Original file size: {original_size:,} bytes")

    width, height = img.size
    img = img.resize((width, height), Image.LANCZOS)

    dest_path = asksaveasfilename(title="[AutoPy] Save compressed image as")
    if not dest_path:
        print("[AutoPy] No save location selected. Exiting.")
        return

    dest_path += "_compressed.JPG"
    img.save(dest_path, quality=85)

    new_size = getsize(dest_path)
    reduction = round((1 - new_size / original_size) * 100, 1)
    print(f"[AutoPy] Compressed file size: {new_size:,} bytes")
    print(f"[AutoPy] Size reduction: {reduction}%")


if __name__ == '__main__':
    compress_image()
