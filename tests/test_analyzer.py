from src.modules.risk_analyzer import RiskAnalyzer
from src.utils.text_normalizer import normalize_for_detection

REQUIRED_KEYS = {
    "risk_score",
    "risk_level",
    "summary",
    "indicators",
    "url_findings",
    "recommendations",
    "disclaimer",
    "heuristics",
}


def test_empty_input_returns_low_risk_and_frozen_keys():
    analyzer = RiskAnalyzer()
    res = analyzer.evaluate_text("   ")
    assert REQUIRED_KEYS.issubset(res.keys())
    assert res["risk_score"] == 0
    assert res["risk_level"] == "LOW"
    assert res["indicators"] == []
    assert res["url_findings"] == []


def test_high_risk_phishing_message_detected():
    analyzer = RiskAnalyzer()
    msg = (
        "URGENT SBI Security: Your account will be blocked in 2 hours due to pending PAN KYC. "
        "Share OTP and update immediately at http://198.51.100.42/sbi-kyc.apk"
    )
    res = analyzer.evaluate_text(msg)
    assert REQUIRED_KEYS.issubset(res.keys())
    assert res["risk_level"] == "HIGH"
    assert res["risk_score"] >= 70
    assert len(res["indicators"]) >= 3
    assert len(res["url_findings"]) == 1


def test_suspicious_job_offer_detected():
    analyzer = RiskAnalyzer()
    msg = "Work from home part-time job! Earn Rs 5000 daily by liking YouTube videos. Pay Rs 500 registration fee."
    res = analyzer.evaluate_text(msg)
    assert res["risk_level"] in {"SUSPICIOUS", "HIGH"}
    assert res["risk_score"] >= 45


def test_benign_message_returns_low_risk():
    analyzer = RiskAnalyzer()
    msg = "Hi team, our project review meeting is scheduled tomorrow at 10:30 AM in Room 204."
    res = analyzer.evaluate_text(msg)
    assert res["risk_level"] == "LOW"
    assert res["risk_score"] < 20


def test_url_shortener_and_mismatch_flagged():
    analyzer = RiskAnalyzer()
    msg = "HDFC Bank alert: Verify your card at http://bit.ly/hdfc-verify-now"
    res = analyzer.evaluate_text(msg)
    assert len(res["url_findings"]) == 1
    assert res["url_findings"][0]["risk"] == "high"
    assert res["risk_score"] >= 45


def test_fallback_without_bert_artifact(tmp_path):
    analyzer = RiskAnalyzer(models_dir=str(tmp_path))
    res = analyzer.evaluate_text("Urgent! Share your bank OTP immediately or account will be suspended.")
    assert REQUIRED_KEYS.issubset(res.keys())
    assert res["risk_level"] in {"SUSPICIOUS", "HIGH"}


def test_text_normalizer_decodes_obfuscation_and_preserves_otp():
    disguised = "URG3NT S.B.I: Complete P@N K-Y-C at hxxp://sbi-kyc-verify[.]in"
    normalized = normalize_for_detection(disguised)
    assert "URGENT" in normalized
    assert "SBI" in normalized
    assert "PAN" in normalized
    assert "KYC" in normalized
    assert "http://sbi-kyc-verify.in" in normalized

    otp_msg = "482910 is your One Time Password (OTP) for HDFC Bank NetBanking login."
    assert "482910" in normalize_for_detection(otp_msg)


def test_adversarial_and_oov_phishing_detected_as_high():
    analyzer = RiskAnalyzer()
    adversarial_samples = [
        "URG3NT S.B.I Security: Account on hold due to pending P@N re-K.Y.C. Update at hxxp://sbi-kyc-verify[.]in",
        "C0ngrats! You w0n Rs 25,000 cashback on P h o n e P e. Claim via bit[.]ly/claim-upi26",
        "ZomatoPay Wallet Alert: Your merchant settlement of Rs 18,400 is frozen due to unverified VPA biometric token. Tap http://zomatopay-vpa-unlock.in",
    ]
    for msg in adversarial_samples:
        res = analyzer.evaluate_text(msg)
        assert res["risk_level"] == "HIGH"
        assert res["risk_score"] >= 70


def test_legitimate_otp_remains_low_after_normalization():
    analyzer = RiskAnalyzer()
    res = analyzer.evaluate_text(
        "482910 is your One Time Password (OTP) for HDFC Bank NetBanking login. Do not share it with anyone."
    )
    assert res["risk_level"] == "LOW"
    assert res["risk_score"] < 20


def test_official_bank_link_marked_safe():
    analyzer = RiskAnalyzer()
    res = analyzer.evaluate_text("Dear Customer, view your monthly e-statement at https://sbi.bank.in/statements")
    assert res["risk_level"] == "LOW"
    assert res["risk_score"] < 20
    assert res["url_findings"][0]["is_official"] is True


def test_lookalike_and_redirect_links_marked_high_spam():
    analyzer = RiskAnalyzer()
    spoofs = [
        "Alert: Verify KYC at https://sbi.co.in.kyc-verify.xyz/login",
        "Security check: https://sb\u0456.bank.in/login",
        "Claim cashback via https://www.google.com/url?q=http://hdfc-kyc-update.in",
    ]
    for msg in spoofs:
        res = analyzer.evaluate_text(msg)
        assert res["risk_level"] == "HIGH"
        assert res["risk_score"] >= 80
        assert res["url_findings"][0]["is_official"] is False


def test_general_everyday_links_judged_by_ml_context():
    analyzer = RiskAnalyzer()
    benign = analyzer.evaluate_text("Check our project repository at https://github.com/seervidinesh882-beep/cyber-safety-app")
    assert benign["risk_level"] == "LOW"
    assert benign["url_findings"][0]["risk"] == "neutral"

    scam_with_general_link = analyzer.evaluate_text(
        "URGENT: Share your bank OTP and UPI PIN immediately on https://example.com/claim-prize"
    )
    assert scam_with_general_link["risk_level"] == "HIGH"