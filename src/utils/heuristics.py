from __future__ import annotations
import re
from src.utils.url_inspector import extract_and_inspect_urls

URGENCY_KEYWORDS = {
    "urgent",
    "immediately",
    "suspended",
    "blocked",
    "frozen",
    "unverified",
    "within 2 hours",
    "within 24 hours",
    "expire",
    "expired",
    "final warning",
    "account on hold",
    "deactivated",
    "kyc pending",
    "update kyc",
    "action required",
    "verify now",
}

FINANCIAL_LURE_KEYWORDS = {
    "won",
    "winner",
    "lottery",
    "cashback",
    "prize",
    "jackpot",
    "guaranteed returns",
    "double your money",
    "earn rs",
    "work from home",
    "part-time job",
    "registration fee",
    "processing fee",
    "free gift",
    "claim reward",
}

SENSITIVE_INFO_KEYWORDS = {
    "otp",
    "one time password",
    "upi pin",
    "mpin",
    "cvv",
    "card number",
    "netbanking password",
    "share pan",
    "pan card",
    "aadhaar",
    "bank details",
}

SUSPICIOUS_ACTION_KEYWORDS = {
    "install apk",
    "download apk",
    "anydesk",
    "teamviewer",
    "quicksupport",
    "screen share",
    "scan qr to receive",
    "approve collect request",
}

IMPERSONATION_KEYWORDS = {
    "sbi",
    "hdfc",
    "icici",
    "axis bank",
    "kotak",
    "pnb",
    "rbi",
    "npci",
    "uidai",
    "income tax",
    "epfo",
    "irctc",
    "india post",
    "customs",
    "trai",
}


def analyze_heuristics(text: str, resolve_redirects: bool = False) -> dict:
    lowered = text.lower()
    indicators: list[dict] = []
    score = 0

    # 1. Automatic URL extraction + 3-Tier Official-First inspection
    url_findings = extract_and_inspect_urls(text, resolve_redirects=resolve_redirects)
    raw_urls = [item["url"] for item in url_findings]
    suspicious_links = [item["url"] for item in url_findings if item.get("risk") == "high"]

    # Also treat unencrypted http:// links accompanied by urgency/action prompts as suspicious
    insecure_action_links = [
        item["url"]
        for item in url_findings
        if item.get("is_official") is not True
        and item["url"].lower().startswith("http://")
        and re.search(r"\b(tap|click|verify|unlock|claim|update|login|kyc|frozen|suspended)\b", lowered)
    ]
    for link in insecure_action_links:
        if link not in suspicious_links:
            suspicious_links.append(link)

    if suspicious_links:
        score += 45
        indicators.append({
            "type": "suspicious_link",
            "title": "Unofficial or Insecure Action URL Detected",
            "severity": "high",
            "evidence": ", ".join(suspicious_links),
        })

    # 2. Urgency & Account Threat Signals
    urgency_hits = [kw for kw in URGENCY_KEYWORDS if kw in lowered]
    if urgency_hits:
        score += min(15 * len(urgency_hits), 30)
        indicators.append({
            "type": "urgency",
            "title": "High-Pressure Urgency Language",
            "severity": "medium",
            "evidence": ", ".join(urgency_hits[:4]),
        })

    # 3. Financial Lures & Job/Lottery Scams
    lure_hits = [kw for kw in FINANCIAL_LURE_KEYWORDS if kw in lowered]
    if lure_hits:
        score += min(18 * len(lure_hits), 36)
        indicators.append({
            "type": "financial_lure",
            "title": "Financial Lure or Upfront Fee Pattern",
            "severity": "high",
            "evidence": ", ".join(lure_hits[:4]),
        })

    # 4. Sensitive Credential / OTP Harvesting
    sensitive_hits = [kw for kw in SENSITIVE_INFO_KEYWORDS if kw in lowered]
    if sensitive_hits:
        score += min(20 * len(sensitive_hits), 35)
        indicators.append({
            "type": "sensitive_info",
            "title": "Requests Sensitive Credentials or OTP",
            "severity": "high",
            "evidence": ", ".join(sensitive_hits[:4]),
        })

    # 5. Dangerous Actions (APK / Remote Access / QR Collect)
    action_hits = [kw for kw in SUSPICIOUS_ACTION_KEYWORDS if kw in lowered]
    if action_hits or any(u.lower().endswith(".apk") for u in raw_urls):
        score += 40
        indicators.append({
            "type": "suspicious_action",
            "title": "High-Risk Action (APK / Screen-Share / QR)",
            "severity": "high",
            "evidence": ", ".join(action_hits[:3]) or "APK download link",
        })

    # 6. Institutional Impersonation
    brand_hits = [kw for kw in IMPERSONATION_KEYWORDS if re.search(rf"\b{re.escape(kw)}\b", lowered)]
    if brand_hits:
        score += 10
        indicators.append({
            "type": "impersonation",
            "title": "References Banking or Government Entity",
            "severity": "low",
            "evidence": ", ".join(brand_hits[:3]),
        })

    return {
        "heuristic_score": min(score, 100),
        "indicators": indicators,
        "url_findings": url_findings,
        "suspicious_links": suspicious_links,
        "raw_urls": raw_urls,
    }