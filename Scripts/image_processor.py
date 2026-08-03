import fitz
import cv2
import numpy as np
from PIL import Image
import io
import os


def pdf_page_to_image(pdf_path, page_no=0):
    """
    Convert a PDF page to a PIL Image.
    """

    document = fitz.open(pdf_path)
    page = document.load_page(page_no)

    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

    img_bytes = pix.tobytes("png")
    image = Image.open(io.BytesIO(img_bytes)).convert("RGB")

    document.close()

    return image


def preprocess_image(image):
    """
    Improve image before OCR.
    Handles RGB, RGBA and grayscale images safely.
    """

    # PIL -> NumPy
    img = np.array(image)

    print("Image Shape:", img.shape)

    # Already grayscale
    if len(img.shape) == 2:
        gray = img

    # RGBA
    elif img.shape[2] == 4:
        gray = cv2.cvtColor(img, cv2.COLOR_RGBA2GRAY)

    # RGB
    elif img.shape[2] == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    else:
        raise ValueError(f"Unsupported image shape: {img.shape}")

    # Remove noise
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    # Threshold
    _, thresh = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    return Image.fromarray(thresh)
    """
    Improve image before OCR.
    """

    # PIL -> NumPy
    img = np.array(image)

    # If RGBA, convert to RGB first
    if len(img.shape) == 3 and img.shape[2] == 4:
        img = cv2.cvtColor(img, cv2.COLOR_RGBA2RGB)

    # RGB -> Gray
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Remove noise
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    # Threshold
    _, thresh = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # Convert back to PIL
    return Image.fromarray(thresh)


def save_preview(image, output_folder, filename="page1_processed.png"):
    """
    Save processed image.
    """

    os.makedirs(output_folder, exist_ok=True)

    filepath = os.path.join(output_folder, filename)

    image.save(filepath)

    print(f"Preview saved to: {filepath}")