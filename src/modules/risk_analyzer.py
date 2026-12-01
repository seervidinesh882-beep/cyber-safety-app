import os
import joblib
from scipy.sparse import csr_matrix, hstack
from src.utils.heuristics import analyze_heuristics
from src.utils.semantic_embedder import DistilBertEmbedder, TRANSFORMERS_AVAILABLE
from src.utils.text_normalizer import normalize_for_detection

try:
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
except ImportError:
    torch = None
    AutoModelForSequenceClassification = None
    AutoTokenizer = None

DISCLAIMER_TEXT = (
    "Automated indicators are decision-support signals, not proof of fraud or safety. "
    "Always verify independently through official channels."
)


class RiskAnalyzer:
    def __init__(self, models_dir: str = "models"):
        vec_path = os.path.join(models_dir, "tfidf_vectorizer.joblib")
        tfidf_path = os.path.join(models_dir, "scam_classifier.joblib")
        bert_path = os.path.join(models_dir, "distilbert_classifier.joblib")

        self.vectorizer = joblib.load(vec_path) if os.path.exists(vec_path) else None
        self.tfidf_model = joblib.load(tfidf_path) if os.path.exists(tfidf_path) else None

        self.embedder = None
        self.bert_model = None
        self.bert_scaler = None
        self.bert_threshold = 0.50
        self.bert_weight = 0.65

        self.ft_tokenizer = None
        self.ft_model = None
        self.device = None

        if TRANSFORMERS_AVAILABLE and os.path.exists(bert_path):
            try:
                loaded_bert = joblib.load(bert_path)
                if isinstance(loaded_bert, dict):
                    self.bert_threshold = float(loaded_bert.get("threshold", 0.50))
                    self.bert_weight = float(loaded_bert.get("bert_weight", 0.65))
                    ft_dir = loaded_bert.get("ft_dir")

                    # Path A: End-to-end fine-tuned DistilBERT directory
                    if (
                        ft_dir
                        and os.path.isdir(ft_dir)
                        and torch is not None
                        and AutoTokenizer is not None
                        and AutoModelForSequenceClassification is not None
                    ):
                        self.device = torch.device(
                            "mps"
                            if torch.backends.mps.is_available()
                            else ("cuda" if torch.cuda.is_available() else "cpu")
                        )
                        self.ft_tokenizer = AutoTokenizer.from_pretrained(ft_dir)
                        self.ft_model = AutoModelForSequenceClassification.from_pretrained(ft_dir).to(self.device)
                        self.ft_model.eval()
                    # Path B: Frozen DistilBERT + StandardScaler + TF-IDF bundle
                    elif "model" in loaded_bert:
                        self.embedder = DistilBertEmbedder()
                        self.bert_model = loaded_bert.get("model")
                        self.bert_scaler = loaded_bert.get("scaler")
                else:
                    self.embedder = DistilBertEmbedder()
                    self.bert_model = loaded_bert
            except Exception:
                self.embedder = None
                self.bert_model = None
                self.bert_scaler = None
                self.ft_tokenizer = None
                self.ft_model = None

    def _predict_positive_prob(self, model, features) -> float:
        probabilities = model.predict_proba(features)[0]
        classes = list(getattr(model, "classes_", []))
        positive_index = classes.index(1) if 1 in classes else -1
        return float(probabilities[positive_index]) * 100.0

    def _calibrate_probability(self, raw_prob: float) -> float:
        if raw_prob >= self.bert_threshold:
            calibrated = 0.50 + 0.50 * (
                (raw_prob - self.bert_threshold) / max(1.0 - self.bert_threshold, 1e-6)
            )
        else:
            calibrated = 0.50 * (raw_prob / max(self.bert_threshold, 1e-6))
        return float(min(max(calibrated * 100.0, 0.0), 100.0))

    def _predict_ml_score(self, clean_text: str) -> float:
        tfidf_prob = None
        if self.tfidf_model is not None and self.vectorizer is not None:
            try:
                X_vec = self.vectorizer.transform([clean_text])
                tfidf_prob = self._predict_positive_prob(self.tfidf_model, X_vec) / 100.0
            except (AttributeError, IndexError, ValueError):
                tfidf_prob = None

        # 1. Fine-tuned DistilBERT + Word/Char TF-IDF Ensemble (best OOV & adversarial accuracy)
        if self.ft_model is not None and self.ft_tokenizer is not None and torch is not None:
            try:
                encoded = self.ft_tokenizer(
                    [clean_text],
                    truncation=True,
                    padding=True,
                    max_length=160,
                    return_tensors="pt",
                )
                with torch.no_grad():
                    logits = self.ft_model(
                        input_ids=encoded["input_ids"].to(self.device),
                        attention_mask=encoded["attention_mask"].to(self.device),
                    ).logits
                    bert_prob = float(torch.softmax(logits, dim=-1)[0, 1].cpu().item())

                if tfidf_prob is not None:
                    blended_prob = (self.bert_weight * bert_prob) + ((1.0 - self.bert_weight) * tfidf_prob)
                else:
                    blended_prob = bert_prob
                return self._calibrate_probability(blended_prob)
            except Exception:
                pass

        # 2. Legacy Fused or Frozen DistilBERT Classifier
        if self.embedder is not None and self.bert_model is not None:
            try:
                emb = self.embedder.encode([clean_text])
                if self.bert_scaler is not None and self.vectorizer is not None:
                    scaled_bert = self.bert_scaler.transform(emb)
                    X_vec = self.vectorizer.transform([clean_text])
                    fused_features = hstack([csr_matrix(scaled_bert), X_vec * 4.0]).tocsr()
                    raw_prob = self._predict_positive_prob(self.bert_model, fused_features) / 100.0
                    return self._calibrate_probability(raw_prob)

                return self._predict_positive_prob(self.bert_model, emb)
            except Exception:
                pass

        # 3. Automatic fallback to TF-IDF classifier
        if tfidf_prob is not None:
            return float(tfidf_prob * 100.0)

        return 0.0

    def _build_recommendations(self, indicator_types: set[str], has_urls: bool) -> list[str]:
        recs = []
        if "sensitive_info" in indicator_types:
            recs.append("Never share OTPs, UPI PINs, passwords, CVV, or KYC documents over messages or calls.")
        if "suspicious_action" in indicator_types:
            recs.append("Do not install APK files, enable screen-sharing apps, or scan QR codes to receive money.")
        if has_urls or "suspicious_link" in indicator_types:
            recs.append("Avoid tapping the link; open the organization's official app or type its verified website manually.")
        if "impersonation" in indicator_types or "urgency" in indicator_types:
            recs.append("Contact the organization using the official customer-care number printed on your card or official website.")
        if "financial_lure" in indicator_types:
            recs.append("Treat guaranteed returns, lottery wins, or upfront task fees as high-risk red flags.")

        if not recs:
            recs.append("No major red flags were detected, but always verify unexpected requests before acting.")
        return recs

    def _build_summary(self, risk_level: str, indicators: list[dict]) -> str:
        count = len(indicators)
        if risk_level == "HIGH":
            return f"High risk: {count} strong scam indicator(s) found, including patterns commonly used in digital fraud."
        if risk_level == "SUSPICIOUS":
            return f"Suspicious: {count} warning sign(s) detected that warrant careful verification before responding."
        if risk_level == "CAUTION":
            return "Caution: Minor risk signals or external links are present; verify the sender independently."
        return "Low risk: No strong fraud patterns were detected in the text, though standard caution still applies."

    def evaluate_text(self, text: str) -> dict:
        if not text or not text.strip():
            return {
                "risk_score": 0,
                "risk_level": "LOW",
                "summary": "No text provided for analysis.",
                "indicators": [],
                "url_findings": [],
                "recommendations": ["Paste a suspicious message, SMS, email, or link to analyze it."],
                "disclaimer": DISCLAIMER_TEXT,
                "heuristics": {
                    "urgency_score": 0,
                    "detected_urgency_words": [],
                    "financial_lures": [],
                    "suspicious_links": [],
                    "raw_urls": [],
                },
                "composite_score": 0,
                "severity": "SAFE / LOW RISK",
                "color": "green",
                "ml_confidence": 0.0,
            }

        # Canonicalize leetspeak, spaced letters, zero-width characters, and defanged URLs
        normalized_text = normalize_for_detection(text)

        heuristic_data = analyze_heuristics(normalized_text)
        indicators = heuristic_data["indicators"]
        url_findings = heuristic_data["url_findings"]
        heuristic_score = heuristic_data["heuristic_score"]

        # 1. ML Classifier Signal (Fine-Tuned DistilBERT + TF-IDF Ensemble with automatic fallback)
        ml_score = self._predict_ml_score(normalized_text)

        # 2. Prevent false positives on clean messages or legitimate OTP alerts
        has_dangerous_action = any(
            ind["type"] in {"suspicious_link", "suspicious_action"} for ind in indicators
        )
        legitimate_context = (
            "do not share" in normalized_text.lower()
            or "never share" in normalized_text.lower()
            or "if you did not request" in normalized_text.lower()
            or "if you did not initiate" in normalized_text.lower()
        )
        if legitimate_context and not has_dangerous_action and not url_findings:
            risk_score = 0
        elif not indicators:
            # Allow strong ML semantic detection on unseen scam wording even without keyword hits
            if ml_score >= 92.0:
                risk_score = int(min(max(ml_score * 0.78, 72), 100))
            elif ml_score >= 75.0:
                risk_score = int(min(max(ml_score * 0.62, 48), 69))
            else:
                risk_score = int(min(ml_score * 0.35, 34))
        elif ml_score < 5.0 and not has_dangerous_action and not url_findings:
            if heuristic_score >= 45:
                risk_score = int(heuristic_score)
            else:
                risk_score = int(min(heuristic_score * 0.30, 19))
        else:
            blended = (heuristic_score * 0.60) + (ml_score * 0.40)
            minimum_score = 70 if has_dangerous_action else heuristic_score * 0.85
            risk_score = int(min(max(blended, minimum_score), 100))

        # 3. Map to agreed 4-tier risk bands
        if risk_score >= 70:
            risk_level = "HIGH"
            legacy_severity = "CRITICAL / HIGH RISK"
            legacy_color = "red"
        elif risk_score >= 45:
            risk_level = "SUSPICIOUS"
            legacy_severity = "SUSPICIOUS / MODERATE RISK"
            legacy_color = "orange"
        elif risk_score >= 20:
            risk_level = "CAUTION"
            legacy_severity = "CAUTION / LOW-MODERATE RISK"
            legacy_color = "orange"
        else:
            risk_level = "LOW"
            legacy_severity = "SAFE / LOW RISK"
            legacy_color = "green"

        indicator_types = {ind["type"] for ind in indicators}
        summary = self._build_summary(risk_level, indicators)
        recommendations = self._build_recommendations(indicator_types, len(url_findings) > 0)

        return {
            "risk_score": risk_score,
            "risk_level": risk_level,
            "summary": summary,
            "indicators": indicators,
            "url_findings": url_findings,
            "recommendations": recommendations,
            "disclaimer": DISCLAIMER_TEXT,
            "heuristics": {
                "urgency_score": heuristic_data["heuristic_score"],
                "detected_urgency_words": [
                    ind["title"] for ind in indicators if ind["type"] == "urgency"
                ],
                "financial_lures": [
                    ind["title"] for ind in indicators if ind["type"] == "financial_lure"
                ],
                "suspicious_links": heuristic_data["suspicious_links"],
                "raw_urls": heuristic_data["raw_urls"],
            },
            "composite_score": risk_score,
            "severity": legacy_severity,
            "color": legacy_color,
            "ml_confidence": round(ml_score, 2),
        }