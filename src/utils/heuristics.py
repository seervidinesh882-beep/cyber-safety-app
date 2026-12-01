import re
from urllib.parse import urlparse

INDICATOR_RULES = {
    "urgency": {
        "title": "Pressure to act quickly",
        "explanation": "Scammers create artificial deadlines or fear of account suspension so you act before verifying.",
        "weight": 20,
        "patterns": [
            r"\bimmediately\b", r"\burgent(?:ly)?\b", r"\bblocked\b", r"\bsuspended\b",
            r"\bpenalty\b", r"\bdisconnected\b", r"\barrest\b", r"\bwarrant\b",
            r"\b24 hours\b", r"\btoday\b", r"\bexpir(?:y|es|ing)\b", r"\bwithin \d+ hours?\b"
        ],
    },
    "sensitive_info": {
        "title": "Request for sensitive details or credentials",
        "explanation": "Legitimate banks, government offices, and companies never ask for your OTP, PIN, CVV, password, or Aadhaar/PAN via message.",
        "weight": 35,
        "patterns": [
            r"\botp\b", r"\bpin\b", r"\bcvv\b", r"\bpassword\b", r"\bkyc\b",
            r"\baadhaar\b", r"\bpan card\b", r"\bbank details\b", r"\bcard number\b",
            r"\bupi pin\b", r"\bverify your account\b"
        ],
    },
    "financial_lure": {
        "title": "Unrealistic financial reward or easy income offer",
        "explanation": "Promises of guaranteed profits, free prizes, or high-paying part-time tasks are common bait in advance-fee and task scams.",
        "weight": 25,
        "patterns": [
            r"\blottery\b", r"\bprize\b", r"\bcashback\b", r"\bpart[- ]time job\b",
            r"\bearn (?:rs|inr|₹|\$)\b", r"\bfree recharge\b", r"\bguaranteed return\b",
            r"\bdouble your money\b", r"\bclaim your reward\b", r"\bwork from home\b"
        ],
    },
    "impersonation": {
        "title": "Possible authority or brand impersonation",
        "explanation": "Messages claiming to be from banks, police, customs, or tax authorities often use official names to build false trust.",
        "weight": 20,
        "patterns": [
            r"\brbi\b", r"\bsbi\b", r"\bhdfc\b", r"\bicici\b", r"\bincome tax\b",
            r"\bcustoms\b", r"\bcbi\b", r"\bcyber cell\b", r"\btrai\b", r"\bepfo\b",
            r"\bcustomer care\b", r"\bhead office\b"
        ],
    },
    "suspicious_action": {
        "title": "Unusual payment or remote-access instruction",
        "explanation": "Asking you to install APK files, use screen-sharing apps, or scan a QR code to receive money is a strong fraud indicator.",
        "weight": 30,
        "patterns": [
            r"\banydesk\b", r"\bteamviewer\b", r"\bquicksupport\b", r"\bdownload apk\b",
            r"\binstall app\b", r"\bscan (?:this )?qr\b", r"\bpay registration fee\b",
            r"\bprocessing fee\b", r"\bclick (?:the )?link below\b"
        ],
    },
}

SHORTENER_DOMAINS = {"bit.ly", "tinyurl.com", "is.gd", "t.co", "rb.gy", "cutt.ly", "shorturl.at"}
HIGH_RISK_TLDS = (".xyz", ".top", ".buzz", ".click", ".loan", ".tk", ".ml", ".ga", ".cf")
BRAND_KEYWORDS = ("sbi", "hdfc", "icici", "axis", "paytm", "phonepe", "gpay", "rbi", "uidai", "irctc", "amazon", "flipkart")
OFFICIAL_DOMAINS = {
    "sbi.co.in", "onlinesbi.sbi", "hdfcbank.com", "icicibank.com", "axisbank.com",
    "paytm.com", "phonepe.com", "rbi.org.in", "uidai.gov.in", "irctc.co.in",
    "amazon.in", "flipkart.com"
}


def analyze_urls(text: str) -> list[dict]:
    """Safely parse URLs without making network requests."""
    raw_matches = re.findall(
        r'(?:https?://|www\.)[^\s<>"{}|\\^`\[\]]+'
        r'|(?:bit\.ly|tinyurl\.com|is\.gd|t\.co|rb\.gy|cutt\.ly|shorturl\.at)/[^\s<>"{}|\\^`\[\]]+',
        text,
        flags=re.IGNORECASE,
    )
    findings = []
    seen = set()

    for raw in raw_matches:
        cleaned = raw.rstrip(".,;:!?)\"'")
        if cleaned in seen:
            continue
        seen.add(cleaned)

        normalized = cleaned if cleaned.lower().startswith(("http://", "https://")) else f"http://{cleaned}"
        parsed = urlparse(normalized)
        host = (parsed.hostname or "").lower()
        reasons = []

        if not host:
            continue

        # 1. Raw IP address host
        if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", host):
            reasons.append("Uses a raw IP address instead of a registered domain name.")

        # 2. URL shortener
        if host in SHORTENER_DOMAINS:
            reasons.append("Uses a link shortener that hides the true destination website.")

        # 3. Direct executable/APK download
        if parsed.path.lower().endswith((".apk", ".exe", ".zip", ".scr")):
            reasons.append("Points directly to a downloadable file (such as an APK), which can install malware.")

        # 4. Uncommon/high-abuse top-level domain
        if host.endswith(HIGH_RISK_TLDS):
            reasons.append(f"Uses an uncommon domain extension ({host.split('.')[-1]}) frequently seen in disposable scam sites.")

        # 5. Insecure HTTP scheme
        if cleaned.lower().startswith("http://"):
            reasons.append("Uses unencrypted HTTP instead of HTTPS.")

        # 6. Lookalike / brand keyword in non-official domain
        is_official = any(host == d or host.endswith(f".{d}") for d in OFFICIAL_DOMAINS)
        if not is_official:
            matched_brands = [b.upper() for b in BRAND_KEYWORDS if b in host]
            if matched_brands:
                reasons.append(
                    f"Contains brand name ({', '.join(matched_brands)}) inside a non-official domain ({host})."
                )

        # 7. Excessive subdomains (e.g., login.verify.bank.example.com)
        if len(host.split(".")) >= 4 and not is_official:
            reasons.append("Has an unusually deep subdomain structure often used to disguise fake login pages.")

        if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", host) or host in SHORTENER_DOMAINS or parsed.path.lower().endswith((".apk", ".exe", ".zip", ".scr")):
            risk = "high"
        elif host.endswith(HIGH_RISK_TLDS) or any(b in host for b in BRAND_KEYWORDS) or len(host.split(".")) >= 4:
            risk = "high"
        elif cleaned.lower().startswith("http://"):
            risk = "medium"
        else:
            risk = "low"

        findings.append({
            "url": cleaned,
            "domain": host,
            "is_suspicious": len(reasons) > 0,
            "risk": risk,
            "reasons": reasons if reasons else ["No obvious structural URL red flags detected; still verify the domain before signing in."]
        })

    return findings


def analyze_heuristics(text: str) -> dict:
    """Extract explainable text indicators and safe URL findings."""
    if not text or not text.strip():
        return {
            "indicators": [],
            "url_findings": [],
            "heuristic_score": 0,
            "raw_urls": [],
            "suspicious_links": [],
        }

    text_lower = text.lower()
    indicators = []
    total_weight = 0

    for ind_type, rule in INDICATOR_RULES.items():
        matched_snippets = []
        for pattern in rule["patterns"]:
            match = re.search(pattern, text_lower)
            if match:
                # Extract actual snippet from original text for evidence
                start, end = match.span()
                snippet = text[max(0, start - 12): min(len(text), end + 12)].strip()
                matched_snippets.append(snippet)

        if matched_snippets:
            total_weight += rule["weight"]
            indicators.append({
                "type": ind_type,
                "title": rule["title"],
                "evidence": matched_snippets[0],
                "explanation": rule["explanation"],
            })

    url_findings = analyze_urls(text)
    suspicious_links = [u["url"] for u in url_findings if u["is_suspicious"]]
    raw_urls = [u["url"] for u in url_findings]

    if suspicious_links:
        total_weight += 35
        indicators.append({
            "type": "suspicious_link",
            "title": "Suspicious link structure detected",
            "evidence": suspicious_links[0],
            "explanation": "The link uses a shortener, unencrypted HTTP, raw IP, or non-official domain lookalike.",
        })
    elif raw_urls:
        total_weight += 10
        indicators.append({
            "type": "link_present",
            "title": "Contains an external web link",
            "evidence": raw_urls[0],
            "explanation": "Messages urging you to tap an embedded link should be verified through an official app or website.",
        })

    return {
        "indicators": indicators,
        "url_findings": url_findings,
        "heuristic_score": min(total_weight, 100),
        "raw_urls": raw_urls,
        "suspicious_links": suspicious_links,
    }