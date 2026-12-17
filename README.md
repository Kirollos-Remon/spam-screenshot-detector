# Spam Screenshot Detector

## 1. Project Overview

Spam Screenshot Detector is an AI-based project that detects spam messages directly from screenshots.

Instead of copying and pasting a message, the user uploads a screenshot. The system extracts the text with OCR, cleans it, and classifies it as **Spam** or **Ham** using a Machine Learning model, with a confidence score and the most influential words.

```text
Screenshot -> OpenCV preprocessing -> OCR (Tesseract) -> Text cleaning -> TF-IDF + Model -> Spam / Ham + Confidence
```

**Demo:** _(add the Streamlit Cloud link here if deployed)_

## 2. Dataset

UCI SMS Spam Collection: _(add the link here)_

## 3. Project Structure

```text
spam-screenshot-detector/
│
├── app.py                  # Streamlit app (Person B)
├── ocr.py                  # OCR: extract_text(image) (Person B)
├── requirements.txt        # (Person B)
├── packages.txt            # tesseract-ocr (Person B)
│
├── sample_images/          # test screenshots + CSV ground truth (Person B)
│
├── notebooks/
│   └── spam_detection.ipynb   # (Person A)
│
├── model/
│   ├── __init__.py
│   ├── preprocess.py       # clean_text(text) (Person A)
│   ├── predict.py          # inference(text) (Person A)
│   └── spam_model.pkl      # exported Pipeline (Person A)
│
├── README.md
├── README_NLP.md           # Person A steps (lives on feature/nlp)
├── README_OCR_APP.md       # Person B steps (lives on feature/ocr-app)
├── CONTRIBUTIONS.md
└── .gitignore
```

## 4. Team Responsibilities

### Abdallah Roshdy — NLP & Machine Learning
Dataset, EDA, text preprocessing, feature extraction, model training and evaluation, exporting the model, `clean_text` and `inference`.
Branch: `feature/nlp`. See `README_NLP.md`.

### Kirollos Remon — OCR & Application
Screenshots set, image preprocessing, OCR, Streamlit app, integration with the model, deployment.
Branch: `feature/ocr-app`. See `README_OCR_APP.md`.

## 5. Shared Contract (names must not change)

| Function | File | Input | Output |
|----------|------|-------|--------|
| `extract_text(image)` | `ocr.py` | PIL image | `str` (empty if no text) |
| `clean_text(text)` | `model/preprocess.py` | `str` | `str` |
| `inference(text)` | `model/predict.py` | `str` | `{"label": "spam"/"ham", "confidence": float, "top_words": [(word, weight), ...]}` |

Model file: `model/spam_model.pkl` (one Pipeline: TF-IDF + model).

## 6. Development Workflow

1. `main` is the stable version. **No direct development on `main`.**
2. Each member works only on their own branch and only on their own files.
3. Shared files (`README.md`, `CONTRIBUTIONS.md`, `.gitignore`) are NOT edited on feature branches. They are updated once on `main` at the end.
4. Do not rename or move files in the structure without telling the other member.
5. New libraries: Person A sends them to Person B, who adds them to `requirements.txt` (same `scikit-learn` version for both).
6. Until the model is ready, the app uses a temporary dummy `inference` with the same output format.
7. When a part is ready: open a Pull Request into `main`, and the other member reviews it.

## 7. How to Run Locally

```bash
git clone https://github.com/Kirollos-Remon/spam-screenshot-detector
cd spam-screenshot-detector
pip install -r requirements.txt
# Install Tesseract OCR on your machine (Windows installer / apt install tesseract-ocr)
streamlit run app.py
```

## 8. Final Project Checklist

- [ ] Notebook runs from the first cell to the last without errors, with the 7 sections in order.
- [ ] Model is evaluated with Precision, Recall, F1 and Confusion Matrix, with justification.
- [ ] `spam_model.pkl`, `preprocess.py` and `predict.py` are ready and tested.
- [ ] OCR works on 30 to 50 screenshots and its quality is measured.
- [ ] Streamlit app works (upload, editable text, result, confidence, top words).
- [ ] OCR and the model are integrated and tested together.
- [ ] Model accuracy on original text vs text after OCR is compared and explained.
- [ ] `requirements.txt` and `packages.txt` (`tesseract-ocr`) are correct.
- [ ] Screenshots in the repo contain no personal data.
- [ ] Repo is public, README is complete, `CONTRIBUTIONS.md` is filled.
- [ ] (Bonus) App is deployed on Streamlit Cloud and the link is in the README.
- [ ] All completed work is merged into `main`.

## 9. Final Stage

1. Final testing of the entire application.
2. Fix remaining bugs and integration issues.
3. Fill `README.md` (demo link, dataset link) and `CONTRIBUTIONS.md`.
4. Clean up unnecessary files.
5. Make sure `main` contains the final working version.

**Project Goal:** Build a complete AI-powered system that detects spam messages directly from screenshots using OCR and Machine Learning.
