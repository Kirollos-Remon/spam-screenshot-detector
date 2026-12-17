from pathlib import Path

import joblib

from model.preprocess import clean_text


_MODEL_PATH = Path(__file__).with_name("spam_model.pkl")
_PIPELINE = joblib.load(_MODEL_PATH)


def inference(text: str) -> dict:
    """Return the predicted label, confidence, and words supporting it."""
    cleaned = clean_text(text)

    classifier = _PIPELINE.named_steps["classifier"]
    vectorizer = _PIPELINE.named_steps["tfidf"]

    probabilities = _PIPELINE.predict_proba([cleaned])[0]
    class_index = int(probabilities.argmax())
    label = str(classifier.classes_[class_index]).lower()

    if label not in {"spam", "ham"}:
        raise ValueError(
            "The saved model must be trained with 'spam' and 'ham' labels. "
            "Check the notebook labels and export the model again."
        )

    top_words = []
    if hasattr(classifier, "coef_") and len(classifier.classes_) == 2:
        # LogisticRegression's binary coefficients point toward classes_[1].
        direction = 1 if label == str(classifier.classes_[1]).lower() else -1
        weights = classifier.coef_[0] * direction

        row = vectorizer.transform([cleaned]).tocsr()
        feature_names = vectorizer.get_feature_names_out()
        contributions = [
            (feature_names[index], float(value * weights[index]))
            for index, value in zip(row.indices, row.data)
            if value * weights[index] > 0
        ]
        top_words = sorted(
            contributions, key=lambda item: item[1], reverse=True
        )[:5]
        top_words = [(word, round(score, 3)) for word, score in top_words]

    return {
        "label": label,
        "confidence": float(probabilities[class_index]),
        "top_words": top_words,
    }