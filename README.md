# 🛡️ Spam Screenshot Detector

Upload a screenshot of a text message and find out if it is **spam** or **ham** (a normal message).

The app reads the text from the image with OCR, cleans it, and classifies it with a Machine Learning model. It shows the result with a confidence score and the words that influenced the decision.

**Live demo:** _add the Streamlit Cloud link here_

```text
Screenshot → OpenCV preprocessing → OCR (Tesseract) → Text cleaning → TF-IDF + Logistic Regression → Spam / Ham + Confidence
```

## Features

- Upload a PNG or JPG screenshot of an SMS or chat message.
- Automatic text extraction with Tesseract OCR, including dark-mode screenshots.
- The extracted text is editable, so OCR mistakes can be fixed before classification.
- Spam / Ham verdict with a confidence score.
- The most influential words behind the prediction.
- A dashboard with counters and a list of recent scans.

## How It Works

1. **Image preprocessing (OpenCV):** the notification bar and conversation header are cropped, the image is converted to grayscale, small images are upscaled, dark-mode images are inverted, and Otsu thresholding is applied.
2. **OCR (Tesseract via pytesseract):** extracts the message text, then removes common phone UI text such as timestamps.
3. **Text cleaning:** lowercase, links and long numbers replaced with `URL` and `NUMBER`, contractions expanded, emojis converted to words, stop words removed, and lemmatization.
4. **Classification:** a TF-IDF vectorizer followed by a Logistic Regression classifier, saved as one scikit-learn pipeline.

## Dataset

[UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection): 5,572 messages (4,825 ham and 747 spam). After removing duplicates, 5,169 messages remain (4,516 ham and 653 spam). The data was split 80/20 with stratification.

## Model Results

The model was trained with Logistic Regression (`class_weight="balanced"`) and tuned with GridSearchCV and stratified cross-validation. Because the data is imbalanced, the spam F1-score was used to compare models and cleaning options, not accuracy.

Results on the test set (1,034 messages):

| Class | Precision | Recall | F1-score |
|-------|-----------|--------|----------|
| Ham   | 0.99 | 0.99 | 0.99 |
| Spam  | 0.92 | 0.93 | 0.92 |

Overall accuracy is 0.98. The confusion matrix shows 892 ham and 122 spam messages classified correctly, 11 ham messages flagged as spam, and 9 spam messages missed.

A Multinomial Naive Bayes baseline reached a spam F1-score of 0.84, so Logistic Regression was selected.

## Tech Stack

Python · Streamlit · scikit-learn · NLTK · OpenCV · Tesseract OCR (pytesseract) · Pandas · NumPy · Matplotlib · Seaborn

## Project Structure

```text
spam-screenshot-detector/
├── app.py                      Streamlit app
├── ocr.py                      OCR: extract_text(image)
├── requirements.txt            Python libraries
├── packages.txt                System packages for Streamlit Cloud (tesseract-ocr)
├── sample_images/              Test screenshots and dataset_mapping.csv (original message text)
├── notebooks/
│   └── spam_detection.ipynb    Data analysis, preprocessing, model building, evaluation, export
├── model/
│   ├── preprocess.py           clean_text(text)
│   ├── predict.py              inference(text)
│   └── spam_model.pkl          Trained pipeline (TF-IDF + Logistic Regression)
├── CONTRIBUTIONS.md
└── README.md
```

## Run Locally

**1. Clone the repository and install the libraries**

```bash
git clone https://github.com/Kirollos-Remon/spam-screenshot-detector
cd spam-screenshot-detector
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, activate the environment with `source venv/bin/activate`.

**2. Install Tesseract OCR** (it is a program, not a Python library)

- **Windows:** download the installer from the [UB Mannheim Tesseract page](https://github.com/UB-Mannheim/tesseract/wiki) and install it.
- **Ubuntu / Debian:** `sudo apt install tesseract-ocr`
- **macOS:** `brew install tesseract`

If the app says Tesseract was not found, add its folder to your `PATH`, or set the full path in the `TESSERACT_CMD` environment variable, for example `C:\Program Files\Tesseract-OCR\tesseract.exe`.

**3. Start the app**

```bash
streamlit run app.py
```

The NLTK data needed for text cleaning is downloaded automatically on the first run.

## Deployment

The app can be deployed on [Streamlit Cloud](https://streamlit.io/cloud): connect this repository and set `app.py` as the entry point. The `packages.txt` file installs Tesseract on the server.

## Limitations

- The model was trained on English messages only.
- OCR quality depends on the screenshot. Blurry or very small images may produce wrong text, which is why the extracted text can be edited.
- The model gives a prediction, not a guarantee. Always be careful with unknown links and senders.

## Team

- **Abdallah Roshdy:** NLP and Machine Learning
- **Kirollos Remon:** OCR and Application

See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) for details.
