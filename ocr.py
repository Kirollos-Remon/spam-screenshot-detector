import os

import cv2
import numpy as np
import pytesseract
from PIL import Image, ImageOps
import re



tesseract_path = os.getenv("TESSERACT_CMD")

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path

def clean_ocr_text(text: str) -> str:
    """
    Remove common mobile UI text from OCR output.
    """

    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if re.fullmatch(r"\d{1,2}:\d{2}\s*(AM|PM)?", line, re.IGNORECASE):
            continue

        if re.search(r"\+\s*Text Message", line, re.IGNORECASE):
            continue

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)



def preprocess_image(image: Image.Image) -> np.ndarray:
    """
    Prepare a screenshot for OCR.
    """

    image = ImageOps.exif_transpose(image).convert("RGB")

    image_np = np.array(image)

    gray = cv2.cvtColor(image_np, cv2.COLOR_RGB2GRAY)

    height, width = gray.shape

    if width < 1200:
        gray = cv2.resize(
            gray,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC
        )

    if np.mean(gray) < 127:
        gray = cv2.bitwise_not(gray)

    processed = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return processed



def extract_text(image: Image.Image) -> str:
    """
    Extract message content while ignoring the notification
    bar and conversation header.
    """

    image = ImageOps.exif_transpose(image).convert("RGB")

    width, height = image.size

    left = 0
    top = int(height * 0.20)
    right = width
    bottom = height

    message_area = image.crop((left, top, right, bottom))

    processed_image = preprocess_image(message_area)

    extracted_text = pytesseract.image_to_string(
        processed_image,
        lang="eng",
        config="--oem 3 --psm 6"
    )

    return clean_ocr_text(extracted_text)