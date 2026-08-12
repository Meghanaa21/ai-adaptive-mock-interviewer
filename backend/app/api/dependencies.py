"""
api/dependencies.py — Shared FastAPI dependency functions.

These are injected into route handlers via FastAPI's Depends() mechanism.
Business logic does NOT belong here — only infrastructure wiring.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.database.connection import get_db  # noqa: F401 — re-exported for route imports
from app.models.user import User

# ── Database ───────────────────────────────────────────────────────────────────
# get_db is re-exported here so all route files import database dependencies
# from one consistent location:
#
#   from app.api.dependencies import get_db

# ── Authentication ─────────────────────────────────────────────────────────────
# HTTPBearer extracts the token from the Authorization: Bearer <token> header.
# auto_error=False means we get None instead of an automatic 403 when the header
# is missing, so we can return a proper 401 with WWW-Authenticate ourselves.
_bearer_scheme = HTTPBearer(auto_error=False)

_CREDENTIALS_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials.",
    headers={"WWW-Authenticate": "Bearer"},
)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    FastAPI dependency that authenticates the request via a JWT Bearer token.

    How it works:
      1. HTTPBearer extracts the Authorization: Bearer <token> header.
         If the header is missing or uses the wrong scheme, credentials is None.
      2. The raw token string is passed to decode_access_token(), which verifies
         the signature and expiry using the existing PyJWT implementation.
      3. The 'sub' claim (user ID as string) is extracted from the decoded payload.
      4. The User is loaded from PostgreSQL by that ID.
      5. If any step fails the request is rejected with HTTP 401.

    Returns:
        The authenticated User ORM object.

    Raises:
        HTTPException 401: For any authentication failure:
          - Missing Authorization header
          - Wrong scheme (not Bearer)
          - Malformed JWT
          - Invalid or tampered signature
          - Expired token
          - Missing or invalid 'sub' claim
          - User no longer exists in the database
    """
    # Step 1 — require a Bearer token
    if credentials is None:
        raise _CREDENTIALS_EXCEPTION

    token = credentials.credentials

    # Step 2 — decode and validate the JWT using the existing security function
    try:
        payload = decode_access_token(token)
    except ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except InvalidTokenError:
        raise _CREDENTIALS_EXCEPTION

    # Step 3 — extract the 'sub' claim (stored as a string user ID)
    sub: str | None = payload.get("sub")
    if sub is None:
        raise _CREDENTIALS_EXCEPTION

    # Step 4 — convert to int and guard against non-numeric values
    try:
        user_id = int(sub)
    except (ValueError, TypeError):
        raise _CREDENTIALS_EXCEPTION

    # Step 5 — load the user from PostgreSQL
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        # User was deleted after the token was issued
        raise _CREDENTIALS_EXCEPTION

    return user
