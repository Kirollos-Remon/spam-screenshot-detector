import re

import contractions
import emoji
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import nltk
for pkg in ("punkt_tab", "stopwords", "wordnet"):
    nltk.download(pkg, quiet=True)

_NEGATIONS = {"not", "no", "nor", "never"}
_STOP_WORDS = set(stopwords.words("english")) - _NEGATIONS
_LEMMATIZER = WordNetLemmatizer()


def clean_text(text: str, *, remove_stopwords: bool = True, lemmatize: bool = True) -> str:
    """Normalize one message; defaults are shared by training and inference."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    text = text.lower()
    text = re.sub(r"https?://\S+|www\.\S+", " url ", text)
    text = re.sub(r"\b\d{4,}\b", " number ", text)
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"@\w+", " ", text)
    text = emoji.demojize(text, delimiters=(" ", " "))
    text = contractions.fix(text)
    text = re.sub(r"[^a-z0-9_\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    tokens = word_tokenize(text)
    if remove_stopwords:
        tokens = [word for word in tokens if word not in _STOP_WORDS]
    if lemmatize:
        tokens = [_LEMMATIZER.lemmatize(word) for word in tokens]
    return " ".join("URL" if token == "url" else "NUMBER" if token == "number" else token for token in tokens)
