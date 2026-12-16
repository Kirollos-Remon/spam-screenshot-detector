# Kirollos Remon — OCR & Application

## 1. Assigned File Structure

You are responsible for the following files:

```text
app.py
ocr.py
requirements.txt
packages.txt

sample_images/
```

## 2. Work Steps

Follow these steps in order:

**Step 1: Environment Setup**
- Install the required Python libraries.
- Configure the OCR dependencies.
- Make sure the environment is ready.

**Step 2: OCR Implementation**
- Implement image text extraction in `ocr.py`.
- Handle uploaded screenshots.
- Extract readable text from images.

**Step 3: OCR Testing**
- Test OCR using the images in `sample_images/`.
- Check the extracted text.
- Handle images with no readable text.

**Step 4: Streamlit Interface**
- Build the application interface in `app.py`.
- Allow users to upload screenshots.
- Display the uploaded image.
- Display the extracted text.

**Step 5: Connect OCR with the Application**
- Connect `app.py` with the OCR functions in `ocr.py`.
- Ensure the complete image-to-text process works correctly.

**Step 6: Integration with NLP Model**
- Connect the application with Person A's prediction function.
- Send the extracted text to the prediction module.
- Receive the classification result.

**Step 7: Display Results**
- Display whether the message is Spam or Ham.
- Display the confidence score if provided by the model.

**Step 8: Testing**
- Test the complete application using different screenshots.
- Ensure that image upload, OCR, prediction, and result display work correctly.

## 3. Final Deliverables

- Working `app.py`.
- Working `ocr.py`.
- Updated `requirements.txt`.
- Updated `packages.txt`.
- Tested application integrated with the NLP module.

**Work Branch:** `feature/ocr-app`
