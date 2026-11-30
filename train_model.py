import json
import os
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split


def train():
    data_path = os.path.join("data", "scam_dataset.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Missing {data_path}. Place your dataset first.")

    df = pd.read_csv(data_path).dropna(subset=["text", "label"]).drop_duplicates(subset=["text"])
    X = df["text"].astype(str)
    y = df["label"].astype(int)

    print(f"Dataset loaded: {len(df)} unique samples (Scam=1: {(y == 1).sum()}, Legit=0: {(y == 0).sum()})")

    # Stratified 80/20 train/test split with fixed seed for reproducibility
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # N-gram TF-IDF vectorizer
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", max_features=3000)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # Train Classifier
    model = LogisticRegression(class_weight="balanced", random_state=42, max_iter=1000)
    model.fit(X_train_vec, y_train)

    # Evaluate on held-out test set
    y_pred = model.predict(X_test_vec)
    acc = accuracy_score(y_test, y_pred)
    precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average="binary", zero_division=0)
    cm = confusion_matrix(y_test, y_pred)

    print("\n--- Held-Out Test Set Evaluation (20% Split) ---")
    print(f"Accuracy : {acc:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall   : {recall:.4f}")
    print(f"F1 Score : {f1:.4f}")
    print("\nConfusion Matrix [ [TN, FP], [FN, TP] ]:")
    print(cm)
    print("\nDetailed Classification Report:")
    print(classification_report(y_test, y_pred, target_names=["Legitimate (0)", "Scam (1)"], zero_division=0))

    # Print any misclassified test samples for error review
    misclassified = X_test[y_test != y_pred]
    if len(misclassified) > 0:
        print("Misclassified Test Examples:")
        for idx, text in misclassified.items():
            print(f"  True={y_test.loc[idx]} Pred={y_pred[list(X_test.index).index(idx)]} | {text}")
    else:
        print("Zero misclassifications on the held-out test set.")

    # Save artifacts & evaluation report into models/ directory
    os.makedirs("models", exist_ok=True)
    joblib.dump(vectorizer, os.path.join("models", "tfidf_vectorizer.joblib"))
    joblib.dump(model, os.path.join("models", "scam_classifier.joblib"))

    metrics_report = {
        "dataset_size": int(len(df)),
        "train_size": int(len(X_train)),
        "test_size": int(len(X_test)),
        "accuracy": round(float(acc), 4),
        "precision": round(float(precision), 4),
        "recall": round(float(recall), 4),
        "f1_score": round(float(f1), 4),
        "confusion_matrix": cm.tolist(),
        "limitations": "Trained on a compact synthetic dataset (60 samples); combines TF-IDF with deterministic rule indicators.",
    }
    with open(os.path.join("models", "evaluation_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics_report, f, indent=2)

    print("\nSUCCESS: Model, vectorizer, and evaluation_metrics.json saved into 'models/' folder.")


if __name__ == "__main__":
    train()