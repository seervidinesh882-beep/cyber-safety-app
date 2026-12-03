from __future__ import annotations
import os
import re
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
        self.bert_weight = 0.80

        self.ft_tokenizer = None
        self.ft_model = None
        self.device = None

        if TRANSFORMERS_AVAILABLE and os.path.exists(bert_path):
            try:
                loaded_bert = joblib.load(bert_path)
                if isinstance(loaded_bert, dict):
                    self.bert_threshold = float(loaded_bert.get("threshold", 0.50))
                    self.bert_weight = float(loaded_bert.get("bert_weight", 0.80))
                    ft_dir = loaded_bert.get("ft_dir")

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

        if self.ft_model is not None and self.ft_tokenizer is not None and torch is not None:
            try:
                encoded = self.ft_tokenizer(
                    [clean_text],
                    truncation=True,
                    padding=True,
                    max_length=192,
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

        if tfidf_prob is not None:
            return float(tfidf_prob * 100.0)

        return 0.0

    def _build_recommendations(self, indicator_types: set[str], has_unofficial_urls: bool, has_official_urls: bool) -> list[str]:
        recs = []
        if "sensitive_info" in indicator_types:
            recs.append("Never share OTPs, UPI PINs, passwords, CVV, or KYC documents over messages or calls.")
        if "suspicious_action" in indicator_types:
            recs.append("Do not install APK files, enable screen-sharing apps, or scan QR codes to receive money.")
        if has_unofficial_urls or "suspicious_link" in indicator_types:
            recs.append("SPAM LINK WARNING: Do not tap unofficial links; open the organization's official app or verified .bank.in/.gov.in site directly.")
        elif has_official_urls:
            recs.append("Official verified domain detected, but never share OTPs/PINs if the message asks for credentials.")
        if "impersonation" in indicator_types or "urgency" in indicator_types:
            recs.append("Contact the organization using the official customer-care number printed on your card or official website.")
        if "financial_lure" in indicator_types:
            recs.append("Treat guaranteed returns, lottery wins, or upfront task fees as high-risk red flags.")

        if not recs:
            recs.append("No major red flags were detected, but always verify unexpected requests before acting.")
        return recs

    def _build_summary(self, risk_level: str, indicators: list[dict], url_findings: list[dict]) -> str:
        count = len(indicators)
        unofficial = [u["domain"] for u in url_findings if u.get("risk") == "high"]
        official = [u["domain"] for u in url_findings if u.get("is_official") is True]

        if unofficial and risk_level == "HIGH":
            domains_str = ", ".join(sorted(set(unofficial)))
            return (
                f"SPAM / HIGH RISK: High-risk link ({domains_str}) + {count} scam indicator(s) detected "
                "across URL, DistilBERT, TF-IDF, and heuristic checks."
            )
        if risk_level == "HIGH":
            return f"High risk: {count} strong scam indicator(s) found across ML and heuristic analysis."
        if risk_level == "SUSPICIOUS":
            return f"Suspicious: {count} warning sign(s) detected that warrant careful verification before responding."
        if risk_level == "CAUTION":
            return "Caution: Promotional or shortened link detected with no credential request; verify the sender independently."
        if official:
            domains_str = ", ".join(sorted(set(official)))
            return f"Safe / Low risk: Verified official link ({domains_str}) with no fraud patterns detected in the message."
        return "Low risk: No strong fraud patterns were detected in the text, though standard caution still applies."

    def evaluate_text(self, text: str, resolve_redirects: bool = False) -> dict:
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

        normalized_text = normalize_for_detection(text)
        lower_text = normalized_text.lower()

        heuristic_data = analyze_heuristics(normalized_text, resolve_redirects=resolve_redirects)
        indicators = list(heuristic_data["indicators"])
        url_findings = heuristic_data["url_findings"]
        heuristic_score = heuristic_data["heuristic_score"]
        ml_score = self._predict_ml_score(normalized_text)

        unofficial_urls = [u for u in url_findings if u.get("risk") == "high"]
        official_urls = [u for u in url_findings if u.get("is_official") is True]
        neutral_urls = [u for u in url_findings if u.get("risk") == "neutral"]
        has_unofficial_urls = len(unofficial_urls) > 0
        has_official_urls = len(official_urls) > 0
        has_only_neutral_urls = len(neutral_urls) > 0 and not has_unofficial_urls and not has_official_urls

        substantive_indicators = [ind for ind in indicators if ind["type"] != "impersonation"]

        # Critical link threats (fake brand domain, raw IP, .apk, homoglyph, open redirect, high-abuse TLD)
        # Only inspect actual high-risk URLs—never plain brand mentions in legitimate bank SMS.
        has_critical_link_threat = any(
            u.get("risk") == "high"
            and any(
                tag in " ".join(u.get("reasons", [])).lower()
                for tag in ("impersonat", "ip", "apk", "homoglyph", "punycode", "redirect", "keyword", "high-abuse")
            )
            for u in unofficial_urls
        ) or any(ind["type"] == "suspicious_action" for ind in indicators)

        has_dangerous_action = has_unofficial_urls or any(
            ind["type"] in {"suspicious_link", "suspicious_action"} for ind in indicators
        )

        has_high_risk_intent = any(
            ind["type"] in {"sensitive_info", "suspicious_action", "urgency", "financial_lure"}
            for ind in indicators
        )

        legitimate_context = (
            "do not share" in lower_text
            or "never share" in lower_text
            or "if you did not request" in lower_text
            or "if you did not initiate" in lower_text
            or ("irdai reg" in lower_text and not has_unofficial_urls and not has_critical_link_threat)
            or ("sebi reg" in lower_text and not has_unofficial_urls and not has_critical_link_threat)
        )

        benign_dev_or_edu_domain = has_only_neutral_urls and all(
            u["domain"].endswith(("github.com", "gitlab.com", ".edu", ".ac.in", "stackoverflow.com"))
            for u in neutral_urls
        )

        # Generalized benign transactional/promotional message (works for ANY legitimate retail/service site)
        is_benign_commercial_msg = (
            bool(url_findings)
            and not has_critical_link_threat
            and not has_high_risk_intent
            and any(
                tok in lower_text
                for tok in (
                    "offer",
                    "offers",
                    "discount",
                    "sale",
                    "collection",
                    "order",
                    "delivered",
                    "delivery",
                    "receipt",
                    "policy",
                    "statement",
                    "invoice",
                    "booking",
                    "ticket",
                    "t&c apply",
                    "unsubscribe",
                    "stop to opt out",
                )
            )
        )

        # Preserve the 97.90% calibrated DistilBERT+TF-IDF boundary (ml_score >= 50.0)
        # while enforcing Tier-1 official safety, benign commercial/edu safety, and Tier-2 phishing escalation.
        if has_critical_link_threat:
            blended = (heuristic_score * 0.45) + (ml_score * 0.55)
            risk_score = int(min(max(blended, 82), 100))
        elif legitimate_context and not has_unofficial_urls:
            risk_score = 0
        elif has_official_urls and not has_unofficial_urls and not has_critical_link_threat:
            risk_score = int(min(ml_score * 0.12, 12))
        elif has_dangerous_action and not is_benign_commercial_msg:
            blended = (heuristic_score * 0.45) + (ml_score * 0.55)
            risk_score = int(min(max(blended, 82), 100))
        elif is_benign_commercial_msg:
            risk_score = 28 if has_unofficial_urls else 15
        elif benign_dev_or_edu_domain and not substantive_indicators:
            risk_score = int(min(ml_score * 0.18, 18))
        elif ml_score >= 50.0:
            if ml_score >= 80.0 or heuristic_score >= 30:
                blended = (ml_score * 0.85) + (heuristic_score * 0.15)
                risk_score = int(min(max(blended, 72), 100))
            else:
                # Calibrated positive prediction (50.0 - 79.9): map cleanly into SUSPICIOUS/HIGH (50 - 75)
                risk_score = int(min(max(50 + (ml_score - 50.0) * 0.80, 50), 100))
        elif self.ft_model is None and self.bert_model is None and heuristic_score >= 45:
            # Fallback mode when running without DistilBERT artifacts (e.g., unit test tmp_path)
            risk_score = int(heuristic_score)
        else:
            # Calibrated negative prediction (ml_score < 50.0) without dangerous links/actions -> LOW (< 20)
            risk_score = int(min(ml_score * 0.35, 18))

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
        summary = self._build_summary(risk_level, indicators, url_findings)
        recommendations = self._build_recommendations(indicator_types, has_unofficial_urls, has_official_urls)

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
                "suspicious_links": [u["url"] for u in unofficial_urls],
                "raw_urls": [u["url"] for u in url_findings],
            },
            "composite_score": risk_score,
            "severity": legacy_severity,
            "color": legacy_color,
            "ml_confidence": round(ml_score, 2),
        }