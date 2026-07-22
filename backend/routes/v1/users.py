# backend/routes/v1/users.py
#
# Example protected route — requires a valid JWT.
# Extend with real DB queries as needed.

from fastapi import APIRouter, Depends

from core.security import get_current_user

router = APIRouter()


@router.get("/me", summary="Get current user")
async def get_me(current_user: dict = Depends(get_current_user)):
    """Returns the decoded JWT payload for the authenticated user."""
    return current_user
