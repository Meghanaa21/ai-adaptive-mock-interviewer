"""
schemas/auth.py — Pydantic schemas for authentication.

Defines the request and response shapes for:
  - User registration
  - User login
  - JWT token response
  - Safe user response (password_hash is never included)

Security contract:
  - password_hash MUST NOT appear in any response schema.
  - Plaintext passwords MUST NOT appear in any response schema.
  - Email is validated structurally using pydantic's EmailStr (backed by email-validator).
"""

from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, field_validator


# ── Request schemas ───────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    """
    Payload for POST /api/auth/register.

    Validates that:
      - name is non-empty after stripping whitespace.
      - email is a structurally valid email address.
      - password meets a minimum length requirement.
    """

    name: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Candidate's display name.",
    )
    email: EmailStr = Field(
        ...,
        description="Candidate's email address. Must be a valid email format.",
    )
    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="Account password. Minimum 8 characters.",
    )

    @field_validator("name", mode="before")
    @classmethod
    def strip_name(cls, v: str) -> str:
        """Strip leading/trailing whitespace from name."""
        if isinstance(v, str):
            v = v.strip()
        return v

    @field_validator("password")
    @classmethod
    def password_not_whitespace_only(cls, v: str) -> str:
        """Reject passwords that are entirely whitespace."""
        if v.strip() == "":
            raise ValueError("Password cannot be only whitespace.")
        return v

    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Jane Candidate",
                "email": "jane@example.com",
                "password": "securepassword",
            }
        }
    }


class LoginRequest(BaseModel):
    """
    Payload for POST /api/auth/login.
    """

    email: EmailStr = Field(
        ...,
        description="Registered email address.",
    )
    password: str = Field(
        ...,
        min_length=1,
        description="Account password.",
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "email": "jane@example.com",
                "password": "securepassword",
            }
        }
    }


# ── Response schemas ──────────────────────────────────────────────────────────

class TokenResponse(BaseModel):
    """
    Response for a successful login.

    Contains the JWT access token and its type.
    Passwords and password hashes are never included.
    """

    access_token: str = Field(..., description="JWT access token.")
    token_type: str = Field(default="bearer", description="Token type, always 'bearer'.")

    model_config = {
        "json_schema_extra": {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
            }
        }
    }


class UserResponse(BaseModel):
    """
    Safe representation of a User for API responses.

    SECURITY: password_hash is deliberately excluded from this schema.
    Only non-sensitive identity and timestamp fields are exposed.
    """

    id: int
    name: str
    email: EmailStr
    created_at: datetime
    updated_at: datetime

    # orm_mode (Pydantic v2: from_attributes) allows constructing this schema
    # directly from a SQLAlchemy User model instance via UserResponse.model_validate(user).
    model_config = {"from_attributes": True}
