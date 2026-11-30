import os
import joblib
from src.utils.heuristics import analyze_heuristics

DISCLAIMER_TEXT = (
    "Automated indicators are decision-support signals, not proof of fraud or safety. "
    "Always verify independently through official channels."
)


class RiskAnalyzer:
    def __init__(self, models_dir: str = "models"):
        vec_path = os.path.join(models_dir, "tfidf_vectorizer.joblib")
        model_path = os.path.join(models_dir, "scam_classifier.joblib")

        if os.path.exists(vec_path) and os.path.exists(model_path):
            self.vectorizer = joblib.load(vec_path)
            self.model = joblib.load(model_path)
        else:
            self.vectorizer = None
            self.model = None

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
                # Legacy compatibility keys for current app.py until Dinesh updates UI
                "composite_score": 0,
                "severity": "SAFE / LOW RISK",
                "color": "green",
                "ml_confidence": 0.0,
            }

        heuristic_data = analyze_heuristics(text)
        indicators = heuristic_data["indicators"]
        url_findings = heuristic_data["url_findings"]
        heuristic_score = heuristic_data["heuristic_score"]

        # 1. ML Classifier Signal (0 - 100)
        if self.model is not None and self.vectorizer is not None:
            try:
                X_vec = self.vectorizer.transform([text])
                probabilities = self.model.predict_proba(X_vec)[0]
                classes = getattr(self.model, "classes_", [])
                positive_index = list(classes).index(1) if 1 in list(classes) else -1
                ml_score = float(probabilities[positive_index]) * 100.0
            except (AttributeError, IndexError, ValueError):
                ml_score = 0.0
        else:
            ml_score = 0.0

        # 2. Prevent false positives on clean messages with zero heuristic indicators
        if not indicators:
            risk_score = int(min(ml_score * 0.35, 34))
        else:
            # Blend heuristic evidence (60%) and ML text pattern score (40%)
            blended = (heuristic_score * 0.60) + (ml_score * 0.40)
            # Ensure strong single-signal threats (like OTP + suspicious link) are not diluted below CAUTION
            risk_score = int(min(max(blended, heuristic_score * 0.85), 100))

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
            # Agreed v1 Output Contract (Section 4 - J6)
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
            # Backwards-compatible keys so existing app.py continues running smoothly
            "composite_score": risk_score,
            "severity": legacy_severity,
            "color": legacy_color,
            "ml_confidence": round(ml_score, 2),
        }