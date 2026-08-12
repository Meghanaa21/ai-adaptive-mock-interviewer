"""
services/auth_service.py — Business logic for authentication.

Rules:
  - Business logic lives here, not inside route handlers.
  - Plaintext passwords are NEVER stored or logged.
  - password_hash is NEVER returned to callers — only the User ORM object.
  - Database errors are handled cleanly without exposing internal details.
"""

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import create_access_token, hash_password, verify_password
from app.models.user import User
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse


def get_user_by_email(db: Session, email: str) -> User | None:
    """
    Look up a User by email address.

    Returns the User ORM object, or None if not found.
    Used internally by auth functions.
    """
    return db.query(User).filter(User.email == email).first()


def register_user(db: Session, data: RegisterRequest) -> User:
    """
    Register a new user.

    Steps:
      1. Check whether the email is already registered.
      2. Hash the plaintext password with bcrypt.
      3. Create the User row with the hashed password.
      4. Commit to the database.
      5. Return the persisted User ORM object.

    Args:
        db:   Active database session (injected via get_db).
        data: Validated registration payload from RegisterRequest schema.

    Returns:
        The newly created User ORM instance.

    Raises:
        ValueError: If the email address is already registered.
        RuntimeError: If an unexpected database error occurs.

    Security:
        - The plaintext password (data.password) is discarded after hashing.
        - password_hash is never returned; callers receive the User ORM object
          which is then filtered through UserResponse before leaving the API.
    """
    # Step 1 — duplicate email check
    existing = get_user_by_email(db, data.email)
    if existing is not None:
        raise ValueError(f"Email address is already registered.")

    # Step 2 — hash the password; discard plaintext immediately
    hashed = hash_password(data.password)

    # Step 3 — build the User record
    user = User(
        name=data.name,
        email=data.email,
        password_hash=hashed,
    )

    # Step 4 — persist
    try:
        db.add(user)
        db.commit()
        db.refresh(user)  # populate server-generated fields (id, created_at, updated_at)
    except IntegrityError:
        db.rollback()
        # Race condition: another request registered the same email between our
        # check and the INSERT.  Treat identically to a detected duplicate.
        raise ValueError("Email address is already registered.")
    except Exception:
        db.rollback()
        raise RuntimeError("An unexpected error occurred while creating the account.")

    # Step 5 — return ORM object (password_hash field is present on the model
    # but MUST NOT be included in the API response — that is enforced by UserResponse)
    return user


def authenticate_user(db: Session, email: str, plain_password: str) -> User | None:
    """
    Verify credentials and return the matching User, or None on failure.

    Returns None (never raises) for both unknown emails and wrong passwords
    so that callers cannot distinguish the two failure modes — this prevents
    email-enumeration attacks.

    Args:
        db:             Active database session.
        email:          Submitted email address.
        plain_password: Submitted plaintext password (discarded after verification).

    Returns:
        The authenticated User ORM object, or None if credentials are invalid.
    """
    user = get_user_by_email(db, email)
    if user is None:
        # Unknown email — return None (same path as wrong password)
        return None

    if not verify_password(plain_password, user.password_hash):
        # Wrong password
        return None

    return user


def login_user(db: Session, data: LoginRequest) -> TokenResponse:
    """
    Authenticate a user and issue a JWT access token.

    Steps:
      1. Verify the submitted credentials via authenticate_user().
      2. Create a JWT containing the user's ID in the 'sub' claim.
      3. Return a TokenResponse with the signed token.

    Args:
        db:   Active database session.
        data: Validated login payload from LoginRequest schema.

    Returns:
        A TokenResponse containing the access token and token type.

    Raises:
        ValueError: If the email is unknown or the password is incorrect.

    Security:
        - The JWT never contains the plaintext password.
        - The JWT never contains the password_hash.
        - The 'sub' claim holds the user ID as a string (standard JWT convention).
        - Token expiry is governed by settings.ACCESS_TOKEN_EXPIRE_MINUTES.
    """
    user = authenticate_user(db, data.email, data.password)
    if user is None:
        # Use a generic message — do not reveal whether the email exists.
        raise ValueError("Incorrect email or password.")

    # JWT payload: only the user ID goes in 'sub'.
    # No password, no password_hash, no sensitive fields.
    token = create_access_token(data={"sub": str(user.id)})

    return TokenResponse(access_token=token, token_type="bearer")
