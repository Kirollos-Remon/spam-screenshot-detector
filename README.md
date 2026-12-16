# Spam Screenshot Detector

## 1. Project Overview

Spam Screenshot Detector is an AI-based project designed to detect spam messages directly from screenshots.

Instead of manually copying and pasting a message, users can upload a screenshot, and the system will extract its text using OCR and classify it as either Spam or Ham using a Machine Learning model.

---

## 2. Project Structure

```text
spam-screenshot-detector/
│
├── app.py
├── ocr.py
├── requirements.txt
├── packages.txt
│
├── sample_images/
│
├── notebooks/
│   └── spam_detection.ipynb
│
├── model/
│   ├── __init__.py
│   ├── preprocess.py
│   ├── predict.py
│   └── spam_model.pkl
│
├── README.md
├── CONTRIBUTIONS.md
└── .gitignore
```

---

## 3. Team Responsibilities

The project is divided into two main parts:

### Abdallah Roshdy — NLP & Machine Learning

Responsible for:
- Dataset exploration.
- Text preprocessing.
- Feature extraction.
- Model training.
- Model evaluation.
- Saving the trained model.
- Developing the prediction functions.

Assigned Branch: `feature/nlp`

See `README_NLP.md` for the assigned files and work steps.

### Kirollos Remon — OCR & Application

Responsible for:
- OCR implementation.
- Screenshot text extraction.
- Streamlit application development.
- Connecting OCR with the application.
- Integrating the NLP prediction module.
- Testing the complete application.

Assigned Branch: `feature/ocr-app`

See `README_OCR_APP.md` for the assigned files and work steps.

---

## 4. Development Workflow

Each team member works independently on their assigned branch.

### Step 1: Main Branch

The `main` branch contains the main project structure and represents the stable version of the project.

Direct development on `main` is not allowed.

### Step 2: Independent Development

Each person works on their assigned branch:

- `feature/nlp`
- `feature/ocr-app`

Each member commits and pushes their changes to their own branch.

### Step 3: Testing Individual Components

Before integration:

- Person A tests the NLP and prediction module independently.
- Person B tests OCR and the Streamlit interface independently.

### Step 4: Integration

After both components are ready:

- Integrate the OCR component with the NLP prediction module.
- Connect the complete workflow.
- Resolve any integration issues.

### Step 5: Pull Requests

Each member creates a Pull Request from their feature branch into `main`.

The changes must be reviewed and tested before merging.

---

## 5. Final Integration Workflow

The expected application workflow is:

```text
       User Uploads Screenshot
                 |
                 v
          Streamlit App
                 |
                 v
             OCR Module
                 |
                 v
           Extracted Text
                 |
                 v
         Text Preprocessing
                 |
                 v
          ML Classification
                 |
                 v
           Prediction Result
                 |
                 v
          Display to User
```

The final application should allow users to upload screenshots and receive a Spam or Ham classification result.

---

## 6. Final Project Checklist

Before considering the project complete, we need to ensure:

- [ ] Dataset exploration and preprocessing are completed.
- [ ] Machine Learning models are trained and evaluated.
- [ ] The final model is saved and tested.
- [ ] OCR successfully extracts text from screenshots.
- [ ] The Streamlit interface works correctly.
- [ ] OCR and NLP modules are successfully integrated.
- [ ] The complete application is tested using different screenshots.
- [ ] Required dependencies are documented.
- [ ] The final project structure is organized.
- [ ] All completed changes are merged into `main`.

---

## 7. Final Stage

After completing development and integration:

1. Perform final testing of the entire application.
2. Fix remaining bugs and integration issues.
3. Update all README files to reflect the actual implementation.
4. Update project documentation.
5. Clean up unnecessary files.
6. Ensure the `main` branch contains the final working version.

---

## 8. Important Notes

- Always work on your assigned branch.
- Do not push unfinished work directly to `main`.
- Coordinate changes to shared files.
- Keep commits organized and meaningful.
- Communicate before changing shared interfaces or file structures.
- Keep the project structure consistent across branches.

**Project Goal:** Build a complete AI-powered system that detects spam messages directly from screenshots using OCR and Machine Learning.
