# Abdallah Roshdy — NLP & Machine Learning

**Work Branch:** `feature/nlp`  (never work directly on `main`)

## 1. Assigned File Structure

You are responsible for the following files (and only these):

```text
notebooks/
└── spam_detection.ipynb

model/
├── __init__.py
├── preprocess.py
├── predict.py
└── spam_model.pkl
```

> Do NOT edit `README.md`, `CONTRIBUTIONS.md`, or `.gitignore` on this branch. These are shared files and will be updated once on `main` at the end.

## 2. The Contract (names must NOT change)

Person B's `app.py` imports these directly. Any rename breaks the app.

| File | Function | Input | Output |
|------|----------|-------|--------|
| `model/preprocess.py` | `clean_text(text)` | `str` | `str` (cleaned text) |
| `model/predict.py` | `inference(text)` | `str` | `dict` (see below) |

```python
{
    "label": "spam" | "ham",          # lowercase, exactly
    "confidence": 0.0 - 1.0,          # float
    "top_words": [("free", 2.3), ...] # words that influenced the decision (may be empty)
}
```

- The model file is `model/spam_model.pkl`.
- It must be a **single Pipeline** (TF-IDF + model) saved with `joblib`, so preprocessing is applied the same way in the app.
- `clean_text` is the ONLY cleaning function. Use it in the notebook and in `predict.py`.

## 3. Notebook Sections (in this exact order)

1. Importing modules
2. Loading data
3. Analysis and Visualization
4. Preprocessing
5. Model building
6. Evaluation
7. Exporting the model

## 4. Work Steps

**Step 1: Importing & Loading Data**
- Dataset: UCI SMS Spam Collection (UCI or Kaggle).
- Check shape, columns, missing values, and duplicates. **Remove duplicates.**

**Step 2: Analysis & Visualization (EDA)**
- Class distribution (the data is imbalanced: this is why Accuracy alone is not enough).
- Message length: spam vs ham.
- Most frequent words per class (bar chart or word cloud).
- Print sample messages from each class.

**Step 3: Preprocessing**
- Lowercase, remove punctuation and extra spaces.
- **Replace** URLs and long numbers with fixed tokens (`URL`, `NUMBER`) instead of deleting them. They are strong spam signals.
- Try stopwords removal and stemming/lemmatization, with and without, and compare.
- Stratified train/test split (80/20). Do not touch the test set until evaluation.

**Step 4: Feature Extraction**
- TF-IDF. Try unigrams, then unigrams + bigrams.
- Explain in the notebook why TF-IDF is better than simple counting.

**Step 5: Model Building**
- Baseline: Naive Bayes.
- Also try Logistic Regression and SVM with `class_weight`.
- Hyperparameter tuning with GridSearch + Stratified Cross-Validation, on the train set only.
- Build everything as one `Pipeline` and **fit on train only** (prevents data leakage).
- Optional: fine-tune DistilBERT and compare with the baseline.

**Step 6: Evaluation (on the test set)**
- Precision, Recall, F1, Confusion Matrix (and Accuracy for reference).
- Write a short paragraph justifying the metrics: a model that always says "ham" gets about 87% accuracy and is useless.
- Error analysis: print the misclassified messages and explain why.

**Step 7: Export & Scripts**
- Save the whole Pipeline: `joblib.dump(pipeline, "model/spam_model.pkl")`.
- Move the cleaning code into `model/preprocess.py` as `clean_text`.
- Implement `inference(text)` in `model/predict.py`, returning the dict above (including `top_words` from model coefficients).
- Test that it works on its own, outside the notebook, with new messages.

## 5. Dependencies

Send Person B the list of libraries you use (for example `scikit-learn`, `joblib`, `pandas`, `nltk`). Person B adds them to `requirements.txt`. Use the **same `scikit-learn` version** on both sides so the `.pkl` loads correctly.

## 6. Final Deliverables

- Completed `spam_detection.ipynb` that runs from the first cell to the last without errors.
- `preprocess.py` and `predict.py`.
- `spam_model.pkl`.
- Your contribution written in `CONTRIBUTIONS.md` (at the end).
