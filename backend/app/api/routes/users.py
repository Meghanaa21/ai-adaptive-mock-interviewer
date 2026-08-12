"""
api/routes/users.py — User profile API routes.

Implements:
  GET /api/users/me  — Return the authenticated user's profile

Routes are intentionally thin; authentication is handled entirely by the
get_current_user() dependency in api/dependencies.py.
"""

from fastapi import APIRouter, Depends

from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.auth import UserResponse

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get the authenticated user's profile",
    description=(
        "Returns the profile of the currently authenticated user. "
        "Requires a valid Bearer JWT in the Authorization header. "
        "Never returns the password or password hash."
    ),
)
def get_me(current_user: User = Depends(get_current_user)) -> UserResponse:
    """
    GET /api/users/me

    Protected endpoint. The JWT in the Authorization header is validated by
    get_current_user() before this handler runs.

    Returns the safe UserResponse — password_hash is excluded by the schema.
    """
    return UserResponse.model_validate(current_user)
