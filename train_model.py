import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import os

def train():
    data_path = os.path.join("data", "scam_dataset.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Missing {data_path}. Place your dataset first.")
    
    df = pd.read_csv(data_path)
    X = df['text'].astype(str)
    y = df['label'].astype(int)

    # N-gram TF-IDF vectorizer (captures phrases like "account blocked", "click here")
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words='english', max_features=3000)
    X_vectorized = vectorizer.fit_transform(X)

    # Train Classifier
    model = LogisticRegression(class_weight='balanced', random_state=42)
    model.fit(X_vectorized, y)

    # Save artifacts into models/ directory
    os.makedirs("models", exist_ok=True)
    joblib.dump(vectorizer, os.path.join("models", "tfidf_vectorizer.joblib"))
    joblib.dump(model, os.path.join("models", "scam_classifier.joblib"))
    print("SUCCESS: Model and vectorizer saved into 'models/' folder.")

if __name__ == "__main__":
    train()