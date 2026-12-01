import re
import unicodedata

_LEET_MAP = str.maketrans({
    "@": "a",
    "$": "s",
    "!": "i",
    "0": "o",
    "1": "i",
    "3": "e",
    "4": "a",
    "5": "s",
    "7": "t",
})


def normalize_for_detection(text: str) -> str:
    """Canonicalize obfuscated text (leetspeak, spaced letters, defanged URLs) while preserving OTP digits."""
    if not text:
        return ""

    # 1. Strip zero-width / invisible characters and normalize fancy Unicode (NFKC)
    cleaned = re.sub(r"[\u200b-\u200f\u202a-\u202e\ufeff]", "", text)
    cleaned = unicodedata.normalize("NFKC", cleaned)

    # 2. Refang disguised URLs (hxxp -> http, [.] or (.) -> .)
    cleaned = re.sub(r"\bhxxps?://", lambda m: m.group(0).replace("xx", "tt"), cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\[\.\]|\(\.\)|\{\.\}", ".", cleaned)

    # 3. Collapse spaced/dotted single letters like "K Y C", "K.Y.C", "O-T-P" -> "KYC", "OTP"
    cleaned = re.sub(
        r"\b(?:[A-Za-z][\s\.\-_]){2,}[A-Za-z]\b",
        lambda m: re.sub(r"[\s\.\-_]", "", m.group(0)),
        cleaned,
    )

    # 4. Decode leetspeak ONLY inside mixed alphanumeric/symbol words (keeps pure 6-digit OTPs intact)
    def _decode_word(match: re.Match) -> str:
        token = match.group(0)
        if token.isdigit():
            return token
        if any(c.isalpha() for c in token):
            decoded = token.translate(_LEET_MAP)
            letters = "".join(c for c in token if c.isalpha())
            if letters and letters.isupper():
                return decoded.upper()
            return decoded
        return token

    cleaned = re.sub(r"[A-Za-z0-9@$!]+", _decode_word, cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()