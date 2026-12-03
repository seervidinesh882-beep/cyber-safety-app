from __future__ import annotations

import ipaddress
import re
from urllib.parse import parse_qs, urlparse

try:
    import requests
except ImportError:
    requests = None

OFFICIAL_REGULATED_SUFFIXES = (
    ".bank.in",
    ".gov.in",
    ".nic.in",
    ".rbi.org.in",
    ".ac.in",
    ".edu.in",
    ".org.in",
)

OFFICIAL_VERIFIED_DOMAINS = {
    # Banking, RBI, NPCI & Insurance
    "rbi.org.in",
    "npci.org.in",
    "uidai.gov.in",
    "incometax.gov.in",
    "epfindia.gov.in",
    "irctc.co.in",
    "indiapost.gov.in",
    "sbi.bank.in",
    "sbi.co.in",
    "onlinesbi.sbi",
    "yonosbi.com",
    "sbigeneral.in",
    "sbilife.co.in",
    "sbicard.com",
    "hdfc.bank.in",
    "hdfcbank.com",
    "icici.bank.in",
    "icicibank.com",
    "axis.bank.in",
    "axisbank.com",
    "kotak.bank.in",
    "kotak.com",
    "pnb.bank.in",
    "pnbindia.in",
    "bankofbaroda.bank.in",
    "bankofbaroda.in",
    "canarabank.com",
    "canarabank.bank.in",
    "indusind.com",
    "indusind.bank.in",
    "idfcfirstbank.com",
    "idfcfirst.bank.in",
    "yes.bank.in",
    "yesbank.in",
    "federalbank.co.in",
    "federal.bank.in",
    "licindia.in",
    # Payments, Telecom, E-commerce & Retail
    "paytm.com",
    "paytmbank.com",
    "phonepe.com",
    "pay.google.com",
    "razorpay.com",
    "billdesk.com",
    "amazon.in",
    "amazonpay.in",
    "flipkart.com",
    "myntra.com",
    "swiggy.com",
    "zomato.com",
    "airtel.in",
    "jio.com",
    "myvi.in",
    "bsnl.co.in",
    "bhimagold.com",
    "bhimajewellers.com",
    "tanishq.co.in",
    "titan.co.in",
}

OFFICIAL_PATH_PREFIXES = (
    ("1kx.in", "/sbigen/"),
)

BENIGN_DEV_OR_EDU_DOMAINS = {
    "github.com",
    "githubusercontent.com",
    "gitlab.com",
    "stackoverflow.com",
    "python.org",
    "docs.python.org",
    "streamlit.io",
    "huggingface.co",
    "leetcode.com",
    "geeksforgeeks.org",
    "wikipedia.org",
    "google.com",
    "youtube.com",
}

PROTECTED_BRAND_DOMAINS = {
    "sbi": {
        "sbi.bank.in",
        "sbi.co.in",
        "onlinesbi.sbi",
        "yonosbi.com",
        "sbigeneral.in",
        "sbilife.co.in",
        "sbicard.com",
    },
    "bhima": {
        "bhimagold.com",
        "bhimajewellers.com",
    },
    "hdfc": {"hdfc.bank.in", "hdfcbank.com"},
    "icici": {"icici.bank.in", "icicibank.com"},
    "axis": {"axis.bank.in", "axisbank.com"},
    "kotak": {"kotak.bank.in", "kotak.com"},
    "pnb": {"pnb.bank.in", "pnbindia.in"},
    "bob": {"bankofbaroda.bank.in", "bankofbaroda.in"},
    "paytm": {"paytm.com", "paytmbank.com"},
    "phonepe": {"phonepe.com"},
    "npci": {"npci.org.in"},
    "uidai": {"uidai.gov.in"},
    "aadhaar": {"uidai.gov.in"},
    "epfo": {"epfindia.gov.in"},
    "irctc": {"irctc.co.in"},
    "indiapost": {"indiapost.gov.in"},
    "incometax": {"incometax.gov.in"},
}

PHISHING_DOMAIN_TOKENS = (
    "kyc",
    "verify",
    "unlock",
    "unblock",
    "reactivate",
    "suspend",
    "vpa",
    "upi-",
    "-upi",
    "wallet-",
    "-wallet",
    "webmail",
    "netbanking",
)

SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
    "buff.ly",
    "rb.gy",
    "cutt.ly",
    "shorturl.at",
    "tiny.cc",
    "rebrand.ly",
}

HIGH_ABUSE_TLDS = {
    ".xyz",
    ".top",
    ".tk",
    ".ml",
    ".ga",
    ".cf",
    ".gq",
    ".club",
    ".online",
    ".site",
    ".work",
    ".click",
    ".link",
    ".buzz",
    ".icu",
}

REDIRECT_PARAM_KEYS = {"url", "q", "u", "redirect", "redirect_url", "next", "target", "dest", "destination"}

SAFE_HEADERS = {
    "User-Agent": "CyberSafetyLinkInspector/1.0 (+non-executing-head-check)",
    "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.8",
}

URL_CANDIDATE_PATTERN = re.compile(
    r"(?:https?://[^\s<>\"'\]\)]+|(?<![@\w.-])(?:[a-z0-9-]+\.)+(?:in|com|org|net|co\.in|bank\.in|gov\.in|nic\.in|ac\.in|edu\.in|ly|xyz|top|tk|ml|ga|cf|gq|club|online|site|work|click|link|buzz|icu|io|me|co|sbi|gy)(?:/[^\s<>\"'\]\)]*)?)",
    flags=re.IGNORECASE,
)


def _normalize_host(hostname: str) -> str:
    host = (hostname or "").strip().lower().rstrip(".")
    if host.startswith("www."):
        host = host[4:]
    return host


def _extract_embedded_redirect_url(parsed_url) -> str | None:
    params = parse_qs(parsed_url.query or "")
    for key, values in params.items():
        if key.lower() in REDIRECT_PARAM_KEYS:
            for val in values:
                if val.lower().startswith(("http://", "https://")):
                    return val
    return None


def _has_homoglyph_or_punycode(hostname: str) -> bool:
    if not hostname or "xn--" in hostname or any(ord(c) > 127 for c in hostname):
        return True
    try:
        ascii_idna = hostname.encode("idna").decode("ascii")
        return "xn--" in ascii_idna
    except UnicodeError:
        return True


def is_official_verified_domain(hostname: str, path: str = "") -> bool:
    host = _normalize_host(hostname)
    norm_path = (path or "").strip().lower()
    if not host or _has_homoglyph_or_punycode(host):
        return False

    if any(host.endswith(suffix) and len(host) > len(suffix) for suffix in OFFICIAL_REGULATED_SUFFIXES):
        return True

    if any(host == dom or host.endswith(f".{dom}") for dom in OFFICIAL_VERIFIED_DOMAINS):
        return True

    return any(
        (host == dom or host.endswith(f".{dom}")) and norm_path.startswith(prefix)
        for dom, prefix in OFFICIAL_PATH_PREFIXES
    )


def is_benign_dev_or_edu_domain(hostname: str) -> bool:
    host = _normalize_host(hostname)
    if not host:
        return False
    return any(host == dom or host.endswith(f".{dom}") for dom in BENIGN_DEV_OR_EDU_DOMAINS)


def _detect_brand_impersonation(hostname: str) -> str | None:
    host = _normalize_host(hostname)
    for brand, official_set in PROTECTED_BRAND_DOMAINS.items():
        if brand in host and not any(host == dom or host.endswith(f".{dom}") for dom in official_set):
            return brand
    return None


def _is_ip_host(hostname: str) -> bool:
    try:
        ipaddress.ip_address(hostname)
        return True
    except ValueError:
        return False


def unshorten_url_safely(url: str, timeout: float = 3.5, max_hops: int = 5) -> dict:
    normalized_url = url if "://" in url else f"https://{url}"
    parsed = urlparse(normalized_url)
    embedded = _extract_embedded_redirect_url(parsed)
    effective_url = embedded or normalized_url
    effective_parsed = urlparse(effective_url if "://" in effective_url else f"http://{effective_url}")
    initial_host = _normalize_host(effective_parsed.hostname or "")

    result = {
        "original_url": url,
        "final_url": effective_url,
        "final_domain": initial_host,
        "was_shortened": any(initial_host == d or initial_host.endswith(f".{d}") for d in SHORTENER_DOMAINS),
        "had_embedded_redirect": embedded is not None,
        "redirect_hops": 1 if embedded else 0,
        "resolved": False,
    }

    if requests is None or not initial_host:
        return result

    session = requests.Session()
    session.max_redirects = max_hops
    try:
        resp = session.head(effective_url, allow_redirects=True, timeout=timeout, headers=SAFE_HEADERS)
        if resp.status_code in {403, 405}:
            resp.close()
            resp = session.get(effective_url, allow_redirects=True, timeout=timeout, stream=True, headers=SAFE_HEADERS)
        final_parsed = urlparse(resp.url)
        final_embedded = _extract_embedded_redirect_url(final_parsed)
        target_after_hop = final_embedded or resp.url
        target_host = _normalize_host(urlparse(target_after_hop).hostname or initial_host)

        result["final_url"] = target_after_hop
        result["final_domain"] = target_host
        result["redirect_hops"] += len(resp.history) + (1 if final_embedded else 0)
        result["resolved"] = True
        resp.close()
    except Exception:
        pass
    finally:
        session.close()

    return result


def inspect_url(url: str, resolve_redirects: bool = True) -> dict:
    raw_parsed = urlparse(url if "://" in url else f"http://{url}")
    raw_host = _normalize_host(raw_parsed.hostname or "")
    raw_is_shortener = any(raw_host == d or raw_host.endswith(f".{d}") for d in SHORTENER_DOMAINS)

    unshortened = unshorten_url_safely(url) if resolve_redirects else {
        "original_url": url,
        "final_url": _extract_embedded_redirect_url(raw_parsed) or url,
        "final_domain": _normalize_host(
            urlparse(_extract_embedded_redirect_url(raw_parsed) or url).hostname or ""
        ),
        "was_shortened": raw_is_shortener,
        "had_embedded_redirect": _extract_embedded_redirect_url(raw_parsed) is not None,
        "redirect_hops": 0,
        "resolved": False,
    }

    target_url = unshortened["final_url"]
    parsed = urlparse(target_url if "://" in target_url else f"http://{target_url}")
    hostname = _normalize_host(parsed.hostname or "")
    path_raw = parsed.path or ""
    path_lower = path_raw.lower()

    # TIER 1: Official verified domain or path-scoped enterprise gateway check
    if is_official_verified_domain(hostname, path_raw) and not path_lower.endswith(".apk"):
        return {
            "url": url,
            "final_url": target_url,
            "domain": hostname,
            "hostname": hostname,
            "tier": "official",
            "is_official": True,
            "verdict": "SAFE (Official Verified Link)",
            "risk": "low",
            "was_shortened": unshortened["was_shortened"],
            "redirect_hops": unshortened["redirect_hops"],
            "reasons": [f"Verified official domain ({hostname})"],
        }

    # TIER 2: High-Risk / Phishing / Obfuscated link indicators
    high_risk_reasons: list[str] = []

    if unshortened.get("had_embedded_redirect"):
        high_risk_reasons.append("Hides an external destination inside an open-redirect link parameter")
    if unshortened["was_shortened"] or raw_is_shortener:
        high_risk_reasons.append("Uses a URL shortener hiding the true destination")
    if hostname and _is_ip_host(hostname):
        high_risk_reasons.append("Uses a raw IP address instead of a registered domain")
    if _has_homoglyph_or_punycode(hostname):
        high_risk_reasons.append("Contains lookalike non-ASCII / Punycode homoglyph characters")
    if path_lower.endswith(".apk") or ".apk?" in target_url.lower():
        high_risk_reasons.append("Links directly to an Android .apk installer")

    impersonated_brand = _detect_brand_impersonation(hostname)
    if impersonated_brand:
        high_risk_reasons.append(f"Impersonates '{impersonated_brand.upper()}' on an unofficial domain ({hostname})")

    if any(tok in hostname for tok in PHISHING_DOMAIN_TOKENS):
        high_risk_reasons.append(f"Domain contains high-risk credential/account-action keyword ({hostname})")

    if any(hostname.endswith(tld) for tld in HIGH_ABUSE_TLDS):
        high_risk_reasons.append(f"Uses a high-abuse top-level domain ({hostname})")

    if high_risk_reasons:
        return {
            "url": url,
            "final_url": target_url,
            "domain": hostname,
            "hostname": hostname,
            "tier": "phishing",
            "is_official": False,
            "verdict": "SPAM / SCAM WARNING (High-Risk Link)",
            "risk": "high",
            "was_shortened": unshortened["was_shortened"],
            "redirect_hops": unshortened["redirect_hops"],
            "reasons": high_risk_reasons,
        }

    # TIER 3: General unverified website (evaluated via DistilBERT + TF-IDF + Heuristics context)
    return {
        "url": url,
        "final_url": target_url,
        "domain": hostname,
        "hostname": hostname,
        "tier": "general",
        "is_official": None,
        "verdict": "GENERAL LINK (Evaluated by ML + Context)",
        "risk": "neutral",
        "was_shortened": unshortened["was_shortened"],
        "redirect_hops": unshortened["redirect_hops"],
        "reasons": [f"General website ({hostname or 'unknown'}); judged using full message context"],
    }


def extract_and_inspect_urls(text: str, resolve_redirects: bool = True) -> list[dict]:
    if not text:
        return []
    raw_urls = URL_CANDIDATE_PATTERN.findall(text)
    seen: set[str] = set()
    findings: list[dict] = []
    for raw in raw_urls:
        cleaned = raw.rstrip(".,;:!?")
        if cleaned in seen:
            continue
        seen.add(cleaned)
        findings.append(inspect_url(cleaned, resolve_redirects=resolve_redirects))
    return findings