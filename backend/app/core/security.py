"""
core/security.py — Authentication security primitives.

Provides:
  - Password hashing and verification (bcrypt 5.x directly)
  - JWT access token creation and decoding (PyJWT 2.x)

Why bcrypt directly (not passlib):
  passlib 1.7.4 is incompatible with bcrypt >= 4.x and is unmaintained.
  Using bcrypt directly is simpler, actively maintained, and has no compatibility issues.

Rules:
  - Plaintext passwords are NEVER stored or logged.
  - The SECRET_KEY is consumed from settings; it is never hardcoded here.
  - Tokens carry a mandatory expiry claim (exp).
  - An expired or tampered token always raises an exception — never returns None.
"""

from datetime import datetime, timedelta, timezone
from typing import Any

import bcrypt
import jwt
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError  # noqa: F401 (re-exported)

from app.core.config import settings

# ── Password hashing ──────────────────────────────────────────────────────────
# bcrypt cost factor: 12 is the industry-standard balance of security vs latency.
_BCRYPT_ROUNDS = 12


def hash_password(plain_password: str) -> str:
    """
    Return a bcrypt hash of the given plaintext password.

    The hash is safe to store in the database.
    The plaintext password is never retained after this call.
    """
    password_bytes = plain_password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=_BCRYPT_ROUNDS)
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Return True if plain_password matches the stored bcrypt hash.

    Uses a constant-time comparison to prevent timing attacks.
    Returns False (never raises) on mismatch so callers can branch cleanly.
    """
    try:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )
    except Exception:
        # Malformed hash or encoding error — treat as verification failure.
        return False


# ── JWT tokens ────────────────────────────────────────────────────────────────

def create_access_token(
    data: dict[str, Any],
    expires_delta: timedelta | None = None,
) -> str:
    """
    Create a signed JWT access token.

    Args:
        data: Claims to embed in the token.  ``sub`` (subject) is the
              conventional field for the user identifier.
        expires_delta: Optional custom lifetime.  Defaults to the value
                       configured in settings (ACCESS_TOKEN_EXPIRE_MINUTES).

    Returns:
        A signed JWT string.
    """
    payload = data.copy()

    if expires_delta is not None:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )

    payload["exp"] = expire

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )


def decode_access_token(token: str) -> dict[str, Any]:
    """
    Decode and validate a JWT access token.

    Args:
        token: A JWT string returned by ``create_access_token``.

    Returns:
        The decoded payload dictionary.

    Raises:
        jwt.ExpiredSignatureError: The token's ``exp`` claim is in the past.
        jwt.InvalidTokenError: The token is malformed or the signature is wrong.
    """
    return jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=[settings.ALGORITHM],
    )
