import re

URGENCY_KEYWORDS = [
    r"\bimmediately\b", r"\burgent\b", r"\bblocked\b", r"\bsuspended\b",
    r"\bpenalty\b", r"\bdisconnected\b", r"\barrest\b", r"\bwarrant\b",
    r"\b24 hours\b", r"\btoday\b", r"\bexpiry\b"
]

FINANCIAL_KEYWORDS = [
    r"\blottery\b", r"\bprize\b", r"\bcashback\b", r"\bpart-time job\b",
    r"\bearn rs\b", r"\bfree recharge\b", r"\binvestment\b"
]

SUSPICIOUS_DOMAINS = [
    r"bit\.ly", r"tinyurl\.com", r"is\.gd", r"\.xyz", r"\.top", r"\.apk"
]

def analyze_heuristics(text: str) -> dict:
    text_lower = text.lower()
    
    # 1. Detect Urgency Markers
    detected_urgency = [word for word in URGENCY_KEYWORDS if re.search(word, text_lower)]
    urgency_score = min(len(detected_urgency) * 30, 100)

    # 2. Detect Financial Lures
    detected_financial = [word for word in FINANCIAL_KEYWORDS if re.search(word, text_lower)]

    # 3. Detect Shortened / Malicious Links or Raw IPs
    urls = re.findall(r'https?://[^\s]+|www\.[^\s]+', text)
    suspicious_links = []
    for url in urls:
        if any(re.search(pattern, url.lower()) for pattern in SUSPICIOUS_DOMAINS) or re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', url):
            suspicious_links.append(url)

    return {
        "urgency_score": urgency_score,
        "detected_urgency_words": [w.replace(r"\b", "") for w in detected_urgency],
        "financial_lures": [w.replace(r"\b", "") for w in detected_financial],
        "suspicious_links": suspicious_links,
        "raw_urls": urls
    }