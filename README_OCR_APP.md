# Kirollos Remon — OCR & Application

**Work Branch:** `feature/ocr-app`  (never work directly on `main`)

## 1. Assigned File Structure

You are responsible for the following files (and only these):

```text
app.py
ocr.py
requirements.txt
packages.txt

sample_images/
```

> Do NOT edit `README.md`, `CONTRIBUTIONS.md`, or `.gitignore` on this branch. These are shared files and will be updated once on `main` at the end.
> Git does not track empty folders: put the screenshots in `sample_images/` (or a `.gitkeep` file) so it appears in the repo.

## 2. The Contract (names must NOT change)

| File | Function | Input | Output |
|------|----------|-------|--------|
| `ocr.py` | `extract_text(image)` | PIL image | `str` (empty string if no text, never raise an error) |

`app.py` uses these imports:

```python
from ocr import extract_text
from model.predict import inference   # written by Person A
```

`inference(text)` returns:

```python
{"label": "spam" | "ham", "confidence": 0.0 - 1.0, "top_words": [("word", weight), ...]}
```

Until Person A's model is ready, use a **temporary dummy `inference`** in `app.py` that returns a fixed result in the same format, then remove it when the real one is merged.

## 3. Work Steps

**Step 1: Environment Setup**
- Install Tesseract on your machine, then `pytesseract`, `opencv-python-headless`, `pillow`, `streamlit`.
- Test on one image and make sure it reads text.

**Step 2: Prepare Screenshots (30 to 50 images)**
- Generated: take messages from the **test set** (not train) and draw them with PIL like a phone chat, varying font and background (light and dark).
- Real: screenshots from the email Spam folder, and normal messages. **Cover any personal data** (names, numbers, emails) before uploading to GitHub.
- Create a CSV with: image name, original text, correct label. This is the ground truth.
- Save everything in `sample_images/`.

**Step 3: Image Preprocessing with OpenCV**
- Convert to grayscale.
- Upscale the image (OCR reads bigger letters better).
- Thresholding (black and white) and noise removal.
- If the image is dark mode, invert it so the text is dark on a light background.
- Try several combinations of these steps.

**Step 4: `extract_text(image)` in `ocr.py`**
- Preprocess the image, run `pytesseract`, and clean the result (extra spaces and lines).
- If there is no text, return an empty string instead of raising an error.

**Step 5: Measure OCR Quality**
- On the 30 to 50 images, compare the OCR text with the original text from the CSV (character or word similarity).
- Compare each preprocessing combination and choose the best one.
- Save the numbers. They go into the presentation.

**Step 6: Streamlit App (`app.py`)**
- Title and short description.
- Upload a PNG or JPG only, and show the image after upload.
- Show the extracted text in an **editable text box** (OCR can make mistakes) before classification.
- Show the result clearly: Spam in red, Ham in green, with the **confidence** (required) and the top words.
- Buttons with ready examples from `sample_images/` so the doctor can test quickly.
- Clear error messages (no text found, file is not an image).

**Step 7: Integration**
- Replace the dummy `inference` with Person A's real `model.predict.inference`.
- Test the full pipeline on all screenshots.

**Step 8: Deployment (Bonus)**
- `requirements.txt` with: `streamlit`, `scikit-learn`, `opencv-python-headless`, `pytesseract`, `pillow`, `joblib` (plus anything Person A sends you). Use `opencv-python-headless`, not the normal `opencv-python`.
- `packages.txt` with one line: `tesseract-ocr` (without it, OCR will not work on Streamlit Cloud).
- Connect the repo to Streamlit Cloud, set `app.py` as the entry point, and test the public link.

## 4. Final Deliverables

- Working `app.py` and `ocr.py`.
- `requirements.txt` and `packages.txt`.
- `sample_images/` with screenshots and the CSV ground truth.
- OCR quality numbers.
- Your contribution written in `CONTRIBUTIONS.md` (at the end).
