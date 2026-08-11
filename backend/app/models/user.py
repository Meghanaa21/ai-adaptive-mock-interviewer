from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class User(Base):
    """
    Represents a registered candidate.

    Fields defined per docs/database.md:
        id, name, email, password_hash, created_at, updated_at
    """

    __tablename__ = "users"

    # ── Primary key ───────────────────────────────────────────────────────────
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    # ── Identity fields ───────────────────────────────────────────────────────
    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,      # enforced at the DB level
        index=True,       # speeds up login lookups by email
    )

    # ── Credentials ───────────────────────────────────────────────────────────
    # Only the hashed value is stored — plaintext passwords are never persisted.
    # Hashing logic will be implemented in Task 4 (core/security.py).
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    # ── Timestamps ────────────────────────────────────────────────────────────
    # server_default uses the DB clock so values are consistent regardless of
    # application timezone.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email!r}>"
