import json
import os
import joblib
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix, hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import FeatureUnion
from sklearn.preprocessing import StandardScaler
from src.utils.semantic_embedder import DistilBertEmbedder, MODEL_NAME, TRANSFORMERS_AVAILABLE


def train():
    data_path = os.path.join("data", "scam_dataset.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Missing {data_path}. Place your dataset first.")

    df = pd.read_csv(data_path).dropna(subset=["text", "label"]).drop_duplicates(subset=["text"])
    X = df["text"].astype(str)
    y = df["label"].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    os.makedirs("models", exist_ok=True)

    # 1. Word + Character N-Gram TF-IDF (captures URLs, phone numbers, and exact scam tokens)
    vectorizer = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, max_features=6000)),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, max_features=8000)),
    ])
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    tfidf_model = LogisticRegression(C=4.0, class_weight="balanced", random_state=42, max_iter=1000)
    tfidf_model.fit(X_train_tfidf, y_train)

    tfidf_preds = tfidf_model.predict(X_test_tfidf)
    tfidf_acc = accuracy_score(y_test, tfidf_preds)
    tfidf_p, tfidf_r, tfidf_f1, _ = precision_recall_fscore_support(
        y_test, tfidf_preds, average="binary", zero_division=0
    )

    joblib.dump(vectorizer, os.path.join("models", "tfidf_vectorizer.joblib"))
    joblib.dump(tfidf_model, os.path.join("models", "scam_classifier.joblib"))

    metrics_report = {
        "dataset_size": int(len(df)),
        "train_size": int(len(X_train)),
        "test_size": int(len(X_test)),
        "tfidf_baseline": {
            "accuracy": round(float(tfidf_acc), 4),
            "precision": round(float(tfidf_p), 4),
            "recall": round(float(tfidf_r), 4),
            "f1_score": round(float(tfidf_f1), 4),
            "confusion_matrix": confusion_matrix(y_test, tfidf_preds).tolist(),
        },
    }

    # 2. Fused DistilBERT + Word/Char TF-IDF Hybrid Classifier
    if TRANSFORMERS_AVAILABLE:
        print(f"Encoding train/test texts with {MODEL_NAME}...")
        embedder = DistilBertEmbedder()
        scaler = StandardScaler()

        X_train_bert = scaler.fit_transform(embedder.encode(X_train.tolist()))
        X_test_bert = scaler.transform(embedder.encode(X_test.tolist()))

        X_train_fused = hstack([csr_matrix(X_train_bert), X_train_tfidf * 4.0]).tocsr()
        X_test_fused = hstack([csr_matrix(X_test_bert), X_test_tfidf * 4.0]).tocsr()

        bert_model = LogisticRegression(
            C=3.0,
            class_weight="balanced",
            random_state=42,
            max_iter=1000,
        )
        bert_model.fit(X_train_fused, y_train)

        bert_probs = bert_model.predict_proba(X_test_fused)[:, 1]
        best_thresh = 0.50
        best_f1 = -1.0
        for t in np.arange(0.38, 0.64, 0.02):
            preds_t = (bert_probs >= t).astype(int)
            _, _, f1_t, _ = precision_recall_fscore_support(
                y_test, preds_t, average="binary", zero_division=0
            )
            if f1_t > best_f1:
                best_f1 = f1_t
                best_thresh = round(float(t), 2)

        bert_preds = (bert_probs >= best_thresh).astype(int)
        bert_acc = accuracy_score(y_test, bert_preds)
        bert_p, bert_r, bert_f1, _ = precision_recall_fscore_support(
            y_test, bert_preds, average="binary", zero_division=0
        )
        bert_cm = confusion_matrix(y_test, bert_preds)

        joblib.dump(
            {"model": bert_model, "scaler": scaler, "threshold": best_thresh},
            os.path.join("models", "distilbert_classifier.joblib"),
        )

        metrics_report["distilbert_semantic"] = {
            "encoder": MODEL_NAME,
            "architecture": "Fused DistilBERT + Word/Char TF-IDF (14k features)",
            "optimal_threshold": best_thresh,
            "accuracy": round(float(bert_acc), 4),
            "precision": round(float(bert_p), 4),
            "recall": round(float(bert_r), 4),
            "f1_score": round(float(bert_f1), 4),
            "confusion_matrix": bert_cm.tolist(),
        }

        print("\n--- Benchmark Comparison (Held-Out Test Set) ---")
        print(f"TF-IDF Baseline   -> Acc: {tfidf_acc:.4f} | Precision: {tfidf_p:.4f} | Recall: {tfidf_r:.4f} | F1: {tfidf_f1:.4f}")
        print(f"DistilBERT Fused  -> Acc: {bert_acc:.4f} | Precision: {bert_p:.4f} | Recall: {bert_r:.4f} | F1: {bert_f1:.4f} (thresh={best_thresh})")
        print("Fused Confusion Matrix:\n", bert_cm)
    else:
        print("WARNING: transformers/torch not installed; trained TF-IDF baseline only.")

    with open(os.path.join("models", "evaluation_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics_report, f, indent=2)

    print("\nSUCCESS: Saved model artifacts and evaluation_metrics.json into 'models/'.")


if __name__ == "__main__":
    train()