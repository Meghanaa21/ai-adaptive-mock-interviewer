from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings

# Engine created once at startup, shared across all requests.
# DATABASE_URL is sourced from the central settings object (which validates it at boot).
engine = create_engine(settings.DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency that provides a database session per request.

    Usage in a route:
        from app.database.connection import get_db
        def my_route(db: Session = Depends(get_db)):
            ...

    The session is always closed after the request completes, whether
    the handler succeeds or raises an exception.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()