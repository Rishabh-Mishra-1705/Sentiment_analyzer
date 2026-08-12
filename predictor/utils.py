import pickle 
import re
from functools import lru_cache

from django.conf import settings
from nltk.stem.porter import PorterStemmer
from nltk.corpus import stopwords
import nltk

try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords')


port_stem = PorterStemmer()
STOPWORDS = set(stopwords.words('english'))

def stemming(content):
    stemmed_content = re.sub('[^a-zA-Z]', ' ', content)
    stemmed_content = stemmed_content.lower()
    stemmed_content = stemmed_content.split()
    stemmed_content = [
        port_stem.stem(word) for word in stemmed_content if word not in STOPWORDS
    ]

    return ' '.join(stemmed_content)

@lru_cache(maxsize=1)
def load_model_and_vectorizer():

    model_path = settings.MODEL_DIR / 'sentiment_model.pkl'
    vectorizer_path = settings.MODEL_DIR / 'vectorizer.pkl'

    if not model_path.exists() or not vectorizer_path.exists():
        raise FileNotFoundError (
            "Model or vectorizer file missing in /model directory"
        )

    with open(model_path, 'rb') as f:
        model = pickle.load(f)

    with open(vectorizer_path, 'rb') as f:
        vectorizer = pickle.load(f)

    return model, vectorizer


def predict_sentiment(text):

    if not text or not text.strip():
        raise ValueError("Input text can't be empty")

    model, vectorizer = load_model_and_vectorizer()

    cleaned = stemming(text)
    vector = vectorizer.transform([cleaned])
    prediction = model.predict(vector)[0]
    probability = model.predict_proba(vector)[0]

    label = "Positive" if prediction == 1 else "Negative"
    confidence = round(float(max(probability)) * 100, 2)

    return {
        "label": label,
        "confidence": confidence,
        "raw_input": text,
        "cleaned_input": cleaned
    }



    

    


    

