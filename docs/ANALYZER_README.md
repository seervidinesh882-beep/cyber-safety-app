# Risk Analyzer Engine — Technical Handoff & Contract (v1.1)

## 1. Hybrid Architecture
- **Rule-Based Indicators (`src/utils/heuristics.py`):** Deterministic detectors for urgency, credential/OTP requests, financial lures, impersonation, suspicious actions, and non-fetching URL inspection.
- **Semantic ML Classifier (`src/utils/semantic_embedder.py`):** Frozen `distilbert-base-uncased` encoder (768-dim mean-pooled embeddings) + Logistic Regression (`models/distilbert_classifier.joblib`), trained on 4,000 balanced SMS/email scam and legitimate examples (`data/scam_dataset.csv`), achieving **95.5% accuracy, precision, and recall** on the 800-row held-out test set, with automatic fallback to TF-IDF (`models/scam_classifier.joblib`).
- **False-Positive Guard:** Messages with zero heuristic indicators are capped below `SUSPICIOUS` (`max score 34`).

## 2. How to Train & Test
- **Train & Benchmark:** `python3 train_model.py` (stratified 80/20 split on 4,000 rows, writes `models/evaluation_metrics.json`).
- **Run Test Suite:** `python3 -m pytest -v` (6 tests covering benign text, KYC/URL scams, job scams, empty input, unseen paraphrased scams, and TF-IDF fallback).

## 3. Frozen Output Contract (`RiskAnalyzer.evaluate_text(text)`)
Returns `risk_score`, `risk_level` (`LOW`, `CAUTION`, `SUSPICIOUS`, `HIGH`), `summary`, `indicators`, `url_findings`, `recommendations`, and `disclaimer`.
