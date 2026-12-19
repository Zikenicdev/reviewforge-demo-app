from __future__ import annotations

import hashlib
import hmac
import secrets


def hash_password(password: str, *, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters long")
    used_salt = salt if salt is not None else secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), used_salt, 100_000)
    return used_salt, digest


def verify_password(password: str, salt: bytes, expected_digest: bytes) -> bool:
    _, actual_digest = hash_password(password, salt=salt)
    return hmac.compare_digest(actual_digest, expected_digest)
