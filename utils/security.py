import hmac
import hashlib

def verify_signature(payload: bytes, signature: str, secret: str) -> bool:
    """Verifies HMAC-SHA256 signature with constant-time comparison."""
    mac = hmac.new(secret.encode('utf-8'), msg=payload, digestmod=hashlib.sha256)
    expected = mac.hexdigest()
    # Use compare_digest to prevent timing attacks
    return hmac.compare_digest(expected, signature)
