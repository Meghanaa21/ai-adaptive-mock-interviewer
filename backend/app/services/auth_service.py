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

from app.core.security import hash_password
from app.models.user import User
from app.schemas.auth import RegisterRequest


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
