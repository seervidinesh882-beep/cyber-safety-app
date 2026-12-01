
import re
from urllib.parse import urlparse


# ==========================================================
# CYBERSAATHI — EXPLAINABLE RISK INDICATOR RULES
# ==========================================================

INDICATOR_RULES = {
    "urgency": {
        "title": "Pressure to act quickly",
        "explanation": (
            "Scammers create artificial deadlines or fear of account "
            "suspension so you act before verifying."
        ),
        "weight": 20,
        "patterns": [
            r"\bimmediately\b",
            r"\burgent(?:ly)?\b",
            r"\bblocked\b",
            r"\bsuspended\b",
            r"\bpenalty\b",
            r"\bdisconnected\b",
            r"\barrest\b",
            r"\bwarrant\b",
            r"\b24 hours\b",
            r"\btoday\b",
            r"\bexpir(?:y|es|ing)\b",
            r"\bwithin \d+ hours?\b",
        ],
    },

    "sensitive_info": {
        "title": "Request for sensitive details or credentials",
        "explanation": (
            "Requests to share OTPs, UPI PINs, passwords, CVVs, "
            "bank details or identity documents through messages "
            "should be treated as suspicious. Never disclose these "
            "details to an unverified person."
        ),
        "weight": 35,
        "patterns": [
            # Sensitive information requested directly
            (
                r"\b(?:share|send|provide|submit|enter|reveal|"
                r"disclose|tell us)\s+(?:your\s+)?"
                r"(?:otp|one[- ]time password|upi pin|pin|cvv|"
                r"password|aadhaar(?: number)?|pan(?: card)?"
                r"(?: number)?|bank details|card number)\b"
            ),

            # Sensitive information followed by a request to provide it
            (
                r"\b(?:otp|one[- ]time password|upi pin|pin|cvv|"
                r"password|aadhaar(?: number)?|pan(?: card)?"
                r"(?: number)?|bank details|card number)\b"
                r".{0,45}\b(?:share|send|provide|submit|enter|"
                r"reveal|disclose)\b"
            ),

            # Explicit requests for account or banking details
            (
                r"\b(?:enter|provide|submit|update|verify|confirm)\s+"
                r"(?:your\s+)?(?:bank|card|account)\s+details\b"
            ),

            # Requests for identity or KYC documents
            (
                r"\b(?:upload|submit|send|share|provide)\s+"
                r"(?:your\s+)?(?:kyc|identity|identity proof|"
                r"aadhaar|pan)"
                r"(?:\s+(?:document|documents|proof|card|details|copy))?\b"
            ),
        ],
    },

    "financial_lure": {
        "title": "Unrealistic financial reward or easy income offer",
        "explanation": (
            "Promises of guaranteed profits, free prizes or "
            "high-paying part-time tasks are common bait in "
            "advance-fee and task scams."
        ),
        "weight": 25,
        "patterns": [
            r"\blottery\b",
            r"\bprize\b",
            r"\bcashback\b",
            r"\bpart[- ]time job\b",
            r"\bearn (?:rs|inr|₹|\$)\b",
            r"\bfree recharge\b",
            r"\bguaranteed return\b",
            r"\bdouble your money\b",
            r"\bclaim your reward\b",
            r"\bwork from home\b",
        ],
    },

    "impersonation": {
        "title": "Possible authority or brand impersonation",
        "explanation": (
            "Messages claiming to be from banks, police, customs "
            "or tax authorities may use official names to build "
            "false trust. Verify the sender independently."
        ),
        "weight": 20,
        "patterns": [
            r"\brbi\b",
            r"\bsbi\b",
            r"\bhdfc\b",
            r"\bicici\b",
            r"\bincome tax\b",
            r"\bcustoms\b",
            r"\bcbi\b",
            r"\bcyber cell\b",
            r"\btrai\b",
            r"\bepfo\b",
            r"\bcustomer care\b",
            r"\bhead office\b",
        ],
    },

    "suspicious_action": {
        "title": "Unusual payment, link or remote-access instruction",
        "explanation": (
            "Requests to follow unfamiliar links, install APK files, "
            "use remote-access tools, pay upfront fees, scan QR codes "
            "to receive money or contact unverified personal numbers "
            "should be independently checked."
        ),
        "weight": 30,
        "patterns": [
            r"\banydesk\b",
            r"\bteamviewer\b",
            r"\bquicksupport\b",
            r"\bdownload apk\b",
            r"\binstall app\b",
            r"\bscan (?:this )?qr\b",
            r"\bpay registration fee\b",
            r"\bprocessing fee\b",
            r"\bclick (?:the|this) (?:unfamiliar |suspicious )?link\b",
            r"\bcall (?:this|the) (?:personal|private|mobile) (?:phone )?number\b",
        ],
    },
}


# ==========================================================
# URL ANALYSIS CONFIGURATION
# ==========================================================

SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "is.gd",
    "t.co",
    "rb.gy",
    "cutt.ly",
    "shorturl.at",
}

HIGH_RISK_TLDS = (
    ".xyz",
    ".top",
    ".buzz",
    ".click",
    ".loan",
    ".tk",
    ".ml",
    ".ga",
    ".cf",
)

BRAND_KEYWORDS = (
    "sbi",
    "hdfc",
    "icici",
    "axis",
    "paytm",
    "phonepe",
    "gpay",
    "rbi",
    "uidai",
    "irctc",
    "amazon",
    "flipkart",
)

OFFICIAL_DOMAINS = {
    "sbi.co.in",
    "onlinesbi.sbi",
    "hdfcbank.com",
    "icicibank.com",
    "axisbank.com",
    "paytm.com",
    "phonepe.com",
    "rbi.org.in",
    "uidai.gov.in",
    "irctc.co.in",
    "amazon.in",
    "flipkart.com",
}


# ==========================================================
# EVIDENCE EXTRACTION
# ==========================================================

def extract_evidence(
    text: str,
    start: int,
    end: int,
    max_chars: int = 260,
) -> str:
    """
    Return readable evidence around a matched indicator.

    Prefer the complete sentence containing the match.
    For very long sentences, return a word-safe context window.
    """

    if not text:
        return ""

    # Find the closest sentence boundary before the match.
    prefix = text[:start]

    previous_boundaries = list(
        re.finditer(r"[.!?](?=\s|$)|\n+", prefix)
    )

    if previous_boundaries:
        sentence_start = previous_boundaries[-1].end()
    else:
        sentence_start = 0

    # Find the next sentence boundary after the match.
    remaining = text[end:]

    next_boundary = re.search(
        r"[.!?](?=\s|$)|\n+",
        remaining,
    )

    if next_boundary:
        sentence_end = end + next_boundary.end()
    else:
        sentence_end = len(text)

    sentence = text[sentence_start:sentence_end].strip()

    # Return the whole sentence when it is reasonably sized.
    if len(sentence) <= max_chars:
        return sentence

    # Very long sentence: retain useful context around the match.
    match_length = end - start
    context_chars = max(max_chars, match_length + 40)

    available_context = max(0, context_chars - match_length)

    left_context = available_context // 2
    right_context = available_context - left_context

    window_start = max(sentence_start, start - left_context)
    window_end = min(sentence_end, end + right_context)

    # Move the left edge to a word boundary.
    if window_start > sentence_start:
        next_space = text.find(" ", window_start, start)

        if next_space != -1:
            window_start = next_space + 1

    # Move the right edge to a word boundary.
    if window_end < sentence_end:
        previous_space = text.rfind(" ", end, window_end)

        if previous_space != -1:
            window_end = previous_space

    excerpt = text[window_start:window_end].strip()

    if window_start > sentence_start:
        excerpt = "…" + excerpt

    if window_end < sentence_end:
        excerpt = excerpt + "…"

    return excerpt


# ==========================================================
# URL ANALYSIS
# ==========================================================

def analyze_urls(text: str) -> list[dict]:
    """
    Safely parse URLs without making network requests.
    """

    raw_matches = re.findall(
        r'(?:https?://|www\.)[^\s<>"{}|\\^`\[\]]+',
        text,
        flags=re.IGNORECASE,
    )

    findings = []
    seen = set()

    for raw in raw_matches:

        cleaned = raw.rstrip(".,;:!?)\"'")

        if not cleaned or cleaned in seen:
            continue

        seen.add(cleaned)

        normalized = (
            cleaned
            if cleaned.lower().startswith(("http://", "https://"))
            else f"http://{cleaned}"
        )

        try:
            parsed = urlparse(normalized)
            host = (parsed.hostname or "").lower()

        except ValueError:
            continue

        if not host:
            continue

        reasons = []

        # 1. Raw IP address host
        if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", host):
            reasons.append(
                "Uses a raw IP address instead of a registered domain name."
            )

        # 2. URL shortener
        if host in SHORTENER_DOMAINS:
            reasons.append(
                "Uses a link shortener that hides the true destination website."
            )

        # 3. Direct executable or APK download
        if parsed.path.lower().endswith(
            (".apk", ".exe", ".zip", ".scr")
        ):
            reasons.append(
                "Points directly to a downloadable file, "
                "which can potentially install harmful software."
            )

        # 4. Uncommon or high-abuse top-level domain
        if host.endswith(HIGH_RISK_TLDS):
            reasons.append(
                f"Uses an uncommon domain extension "
                f"({host.split('.')[-1]}) that may be associated "
                "with disposable scam websites."
            )

        # 5. Insecure HTTP scheme
        if cleaned.lower().startswith("http://"):
            reasons.append(
                "Uses unencrypted HTTP instead of HTTPS."
            )

        # 6. Brand keyword in a non-official domain
        is_official = any(
            host == domain or host.endswith(f".{domain}")
            for domain in OFFICIAL_DOMAINS
        )

        if not is_official:

            matched_brands = [
                brand.upper()
                for brand in BRAND_KEYWORDS
                if brand in host
            ]

            if matched_brands:
                reasons.append(
                    f"Contains brand name "
                    f"({', '.join(matched_brands)}) inside a "
                    f"non-official domain ({host})."
                )

        # 7. Excessively deep subdomain structure
        if len(host.split(".")) >= 4 and not is_official:
            reasons.append(
                "Has an unusually deep subdomain structure "
                "that may disguise the actual destination."
            )

        findings.append({
            "url": cleaned,
            "domain": host,
            "is_suspicious": len(reasons) > 0,
            "reasons": (
                reasons
                if reasons
                else [
                    "No obvious structural URL red flags detected; "
                    "still verify the domain before signing in."
                ]
            ),
        })

    return findings


# ==========================================================
# MAIN HEURISTIC ANALYSIS
# ==========================================================

def analyze_heuristics(text: str) -> dict:
    """
    Extract explainable text indicators and safe URL findings.

    Maintains the output structure expected by RiskAnalyzer.
    """

    if not text or not text.strip():

        return {
            "indicators": [],
            "url_findings": [],
            "heuristic_score": 0,
            "raw_urls": [],
            "suspicious_links": [],
        }

    indicators = []
    total_weight = 0

    # ------------------------------------------------------
    # 1. Text-based indicator detection
    # ------------------------------------------------------

    for ind_type, rule in INDICATOR_RULES.items():

        matched_spans = []

        for pattern in rule["patterns"]:

            # Match against the original text so character offsets
            # always correspond to the original string.
            for match in re.finditer(
                pattern,
                text,
                flags=re.IGNORECASE,
            ):

                matched_spans.append(match)

        if not matched_spans:
            continue

        # Use the earliest match in the original message.
        best_match = min(
            matched_spans,
            key=lambda item: item.start(),
        )

        evidence = extract_evidence(
            text,
            best_match.start(),
            best_match.end(),
        )

        total_weight += rule["weight"]

        indicators.append({
            "type": ind_type,
            "title": rule["title"],
            "evidence": evidence,
            "explanation": rule["explanation"],
        })

    # ------------------------------------------------------
    # 2. URL detection
    # ------------------------------------------------------

    url_findings = analyze_urls(text)

    suspicious_links = [
        item["url"]
        for item in url_findings
        if item["is_suspicious"]
    ]

    raw_urls = [
        item["url"]
        for item in url_findings
    ]

    # ------------------------------------------------------
    # 3. URL indicator creation
    # ------------------------------------------------------

    if suspicious_links:

        total_weight += 35

        indicators.append({
            "type": "suspicious_link",
            "title": "Suspicious link structure detected",
            "evidence": suspicious_links[0],
            "explanation": (
                "The link uses a shortener, unencrypted HTTP, "
                "raw IP address, or a potentially deceptive "
                "non-official domain."
            ),
        })

    elif raw_urls:

        total_weight += 10

        indicators.append({
            "type": "link_present",
            "title": "Contains an external web link",
            "evidence": raw_urls[0],
            "explanation": (
                "Messages urging you to open embedded links "
                "should be verified through an official app "
                "or website."
            ),
        })

    # ------------------------------------------------------
    # 4. Return existing analyzer-compatible structure
    # ------------------------------------------------------

    return {
        "indicators": indicators,
        "url_findings": url_findings,
        "heuristic_score": min(total_weight, 100),
        "raw_urls": raw_urls,
        "suspicious_links": suspicious_links,
    }
