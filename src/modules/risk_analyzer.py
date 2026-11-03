import os
import joblib
from src.utils.heuristics import analyze_heuristics

class RiskAnalyzer:
    def __init__(self):
        vec_path = os.path.join("models", "tfidf_vectorizer.joblib")
        model_path = os.path.join("models", "scam_classifier.joblib")
        
        if os.path.exists(vec_path) and os.path.exists(model_path):
            self.vectorizer = joblib.load(vec_path)
            self.model = joblib.load(model_path)
        else:
            self.vectorizer = None
            self.model = None

    def evaluate_text(self, text: str) -> dict:
        heuristics = analyze_heuristics(text)
        
        # 1. ML Model Probability Score
        if self.model and self.vectorizer and text.strip():
            X_vec = self.vectorizer.transform([text])
            ml_prob = float(self.model.predict_proba(X_vec)[0][1]) * 100
        else:
            ml_prob = 0.0

        # 2. Rule-Based Heuristic Penalties
        # Shortened or high-risk domain adds an immediate strong penalty
        link_penalty = 50 if heuristics["suspicious_links"] else (15 if heuristics["raw_urls"] else 0)
        urgency_penalty = heuristics["urgency_score"]
        financial_penalty = 30 if heuristics["financial_lures"] else 0

        heuristic_score = min(urgency_penalty + link_penalty + financial_penalty, 100)

        # 3. Balanced Composite Score (50% ML + 50% Rule-Based Heuristics)
        composite_score = int(min((ml_prob * 0.5) + (heuristic_score * 0.5), 100))

        # 4. Calibrated Thresholds
        if composite_score >= 60:
            severity = "CRITICAL / HIGH RISK"
            color = "red"
        elif composite_score >= 35:
            severity = "SUSPICIOUS / MODERATE RISK"
            color = "orange"
        else:
            severity = "SAFE / LOW RISK"
            color = "green"

        return {
            "composite_score": composite_score,
            "severity": severity,
            "color": color,
            "ml_confidence": round(ml_prob, 2),
            "heuristics": heuristics
        }