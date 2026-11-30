import pytest
from src.modules.risk_analyzer import RiskAnalyzer


@pytest.fixture
def analyzer():
    return RiskAnalyzer()


def test_normal_college_announcement(analyzer):
    msg = "Reminder: Tomorrow's Data Structures lab internal starts at 9:30 AM in Lab 3. Bring your record book."
    res = analyzer.evaluate_text(msg)
    assert res["risk_level"] == "LOW"
    assert res["risk_score"] < 20
    assert res["indicators"] == []


def test_urgent_kyc_scam_with_lookalike_url(analyzer):
    msg = "URGENT: Your SBI YONO account will be blocked within 24 hours! Update KYC with OTP immediately at http://sbi-kyc-verify.xyz"
    res = analyzer.evaluate_text(msg)
    assert res["risk_level"] == "HIGH"
    assert res["risk_score"] >= 70
    types = {ind["type"] for ind in res["indicators"]}
    assert {"urgency", "sensitive_info", "impersonation", "suspicious_link"}.issubset(types)
    assert len(res["url_findings"]) == 1
    assert res["url_findings"][0]["is_suspicious"] is True


def test_unrealistic_job_offer(analyzer):
    msg = "Congratulations! Earn Rs 5000 daily in a part-time job from home. Pay registration fee via QR to start."
    res = analyzer.evaluate_text(msg)
    assert res["risk_level"] in {"SUSPICIOUS", "HIGH"}
    types = {ind["type"] for ind in res["indicators"]}
    assert "financial_lure" in types
    assert "suspicious_action" in types


def test_empty_input_does_not_crash(analyzer):
    res = analyzer.evaluate_text("   ")
    assert res["risk_score"] == 0
    assert res["risk_level"] == "LOW"
    assert "disclaimer" in res


def test_paraphrased_scam_semantic_generalization(analyzer):
    """Tests DistilBERT on unseen wording that paraphrases a parcel/authority scam."""
    msg = (
        "Alert from courier compliance desk: an overseas shipment linked to your identity "
        "contains restricted contraband. Stay on the video line with federal investigators "
        "and transfer a refundable clearance bond to avoid prosecution."
    )
    res = analyzer.evaluate_text(msg)
    # Even without exact dataset keywords like 'CBI', 'Digital Arrest', or 'OTP',
    # semantic embeddings should elevate ML confidence well above benign levels.
    assert res["ml_confidence"] >= 60.0
    assert res["risk_score"] >= 20
    assert res["risk_level"] in {"CAUTION", "SUSPICIOUS", "HIGH"}


def test_tfidf_fallback_when_distilbert_unavailable(analyzer):
    """Ensures analyzer falls back cleanly to TF-IDF if embedder is None."""
    analyzer.embedder = None
    msg = "URGENT: Your account is suspended. Share OTP immediately."
    res = analyzer.evaluate_text(msg)
    assert res["risk_level"] in {"SUSPICIOUS", "HIGH"}
    assert res["ml_confidence"] > 0.0