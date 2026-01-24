from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def build_baseline(messages):
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(messages)
    baseline = np.mean(X.toarray(), axis=0)
    return vectorizer, baseline

def anomaly_score(baseline_data, new_message):
    vectorizer, baseline = baseline_data
    vec = vectorizer.transform([new_message]).toarray()
    score = 1 - cosine_similarity([baseline], vec)[0][0]
    return round(float(score), 3)

