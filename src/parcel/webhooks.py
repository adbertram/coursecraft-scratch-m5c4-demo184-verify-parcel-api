import hashlib
import hmac
import os


def sign(payload: bytes) -> str:
    secret = os.environ.get("WEBHOOK_SIGNING_SECRET", "").strip()
    if not secret:
        raise RuntimeError("WEBHOOK_SIGNING_SECRET is not set")
    return hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
