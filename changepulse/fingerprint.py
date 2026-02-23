import hashlib

def fingerprint(normalized_text: str) -> str:
    """
    Return SHA-256 hex digest for already-normalized text.
    """
    data = normalized_text.encode("utf-8", errors="strict")
    return hashlib.sha256(data).hexdigest()