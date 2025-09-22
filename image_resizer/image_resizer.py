"""
AutoPy - Image Resizer
Author: Mohamed Solaiman
Description: Resizes images to specified dimensions using OpenCV.
Supports command-line arguments for width, height, and output name.
Built while learning image processing with Python.
"""


import cv2
import os
import argparse


def parse_arguments():
    """Set up and return parsed CLI arguments."""
    parser = argparse.ArgumentParser(
        description="[AutoPy] Resize images to custom dimensions"
    )
    parser.add_argument(
        '-f', type=str,
        help='Path to the target image (default: demo.jpeg)',
        default=os.path.dirname(__file__) + '/demo.jpeg'
    )
    parser.add_argument(
        '-rw', type=int,
        help='Target width in pixels (default: 640)',
        default=640
    )
    parser.add_argument(
        '-rh', type=int,
        help='Target height in pixels (default: 480)',
        default=480
    )
    parser.add_argument(
        '-n', type=str,
        help='Custom output filename'
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()
    img_path = args.f
    target_w = args.rw
    target_h = args.rh

    if args.n:
        output_name = args.n
    else:
        base_name = img_path.split('/')[-1].split('.')[0]
        output_name = f"{base_name}_{target_w}x{target_h}.jpeg"

    # Validate image path
    while True:
        img = cv2.imread(img_path)
        if img is None:
            print("[AutoPy] Invalid path. Please try again.")
            img_path = input("[AutoPy] Enter the image path: ")
        else:
            break

    orig_h, orig_w = img.shape[:2]
    print(f"[AutoPy] Original size: {orig_w} x {orig_h}")

    # Validate target dimensions
    while True:
        try:
            if target_w > orig_w:
                raise RuntimeError(f"Target width must be <= {orig_w}")
            if target_h > orig_h:
                raise RuntimeError(f"Target height must be <= {orig_h}")
            break
        except RuntimeError as err:
            print(f"[AutoPy] {err}")
            target_w = int(input("[AutoPy] Enter new width: "))
            target_h = int(input("[AutoPy] Enter new height: "))

    resized = cv2.resize(img, (target_w, target_h))
    output_path = os.path.join(os.path.dirname(__file__), output_name)
    cv2.imwrite(output_path, resized)

    print(f"[AutoPy] Resized image saved to: {output_path}")
    print(f"[AutoPy] New dimensions: {target_w} x {target_h}")
