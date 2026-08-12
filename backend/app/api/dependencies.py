"""
api/dependencies.py — Shared FastAPI dependency functions.

These are injected into route handlers via FastAPI's Depends() mechanism.
Business logic does NOT belong here — only infrastructure wiring.
"""

from collections.abc import Generator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db  # noqa: F401 — re-exported for route imports

# get_db is defined in database/connection.py and re-exported here so that
# all route files have a single import path for database dependencies:
#
#   from app.api.dependencies import get_db
#
# Additional dependencies (e.g. get_current_user) will be added in later tasks.
