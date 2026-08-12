"""
api/routes/auth.py — Authentication API routes.

Implements:
  POST /api/auth/register  — User registration
  POST /api/auth/login     — Login and JWT issuance

Routes are intentionally thin: input validation is handled by Pydantic schemas,
business logic is handled by auth_service, and this file only wires them together.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserResponse
from app.services.auth_service import login_user, register_user

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user account",
    description=(
        "Creates a new candidate account. "
        "Returns the created user without exposing password or password hash."
    ),
)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db),
) -> UserResponse:
    """
    POST /api/auth/register

    Accepts a registration payload, creates a new user, and returns
    the safe user representation.

    Errors:
      - 400 Bad Request — email already registered
      - 422 Unprocessable Entity — validation failure (handled by FastAPI/Pydantic)
      - 500 Internal Server Error — unexpected database failure
    """
    try:
        user = register_user(db, data)
    except ValueError as e:
        # Duplicate email or other expected business rule violation
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except RuntimeError:
        # Unexpected DB error — do not expose internal details
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred. Please try again later.",
        )

    return UserResponse.model_validate(user)


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="Login and receive a JWT access token",
    description=(
        "Authenticates the user with email and password. "
        "Returns a signed JWT access token on success."
    ),
)
def login(
    data: LoginRequest,
    db: Session = Depends(get_db),
) -> TokenResponse:
    """
    POST /api/auth/login

    Authenticates credentials and returns a JWT access token.

    Errors:
      - 401 Unauthorized — unknown email or wrong password (generic message)
      - 422 Unprocessable Entity — validation failure (handled by FastAPI/Pydantic)
    """
    try:
        token_response = login_user(db, data)
    except ValueError as e:
        # Incorrect credentials — always 401 (never 404, to prevent email enumeration)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )

    return token_response
