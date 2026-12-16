# Abdallah Roshdy — NLP & Machine Learning

## 1. Assigned File Structure

You are responsible for the following files:

```text
notebooks/
└── spam_detection.ipynb

model/
├── __init__.py
├── preprocess.py
├── predict.py
└── spam_model.pkl
```

## 2. Work Steps

Follow these steps in order:

**Step 1: Dataset Exploration**
- Load the dataset.
- Understand the dataset structure.
- Check missing values and duplicates.
- Explore Spam and Ham distribution.

**Step 2: Data Preprocessing**
- Clean the text data.
- Handle unnecessary characters.
- Apply suitable text preprocessing techniques.

**Step 3: Feature Extraction**
- Convert text into numerical features.
- Apply suitable text vectorization techniques.

**Step 4: Model Training**
- Train suitable Machine Learning models.
- Compare their performance.
- Select the best-performing model.

**Step 5: Model Evaluation**
- Evaluate the selected model.
- Use Accuracy, Precision, Recall, F1-Score, and Confusion Matrix.

**Step 6: Save the Model**
- Save the trained model in `model/spam_model.pkl`.
- Save any additional required files, such as the vectorizer.

**Step 7: Implement Preprocessing Functions**
- Move reusable preprocessing code into `model/preprocess.py`.

**Step 8: Implement Prediction Function**
- Create the prediction logic in `model/predict.py`.
- Make it accept text as input and return the predicted class.

**Step 9: Testing**
- Test the complete prediction pipeline using new messages.
- Ensure that the saved model works independently of the notebook.

## 3. Final Deliverables

- Completed `spam_detection.ipynb`.
- `preprocess.py`.
- `predict.py`.
- Trained model and required supporting files.

**Work Branch:** `feature/nlp`
