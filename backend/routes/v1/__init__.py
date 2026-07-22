# backend/routes/v1/__init__.py
# Aggregate all v1 sub-routers into a single router.
from fastapi import APIRouter
from routes.v1 import health, auth, users

router = APIRouter()
router.include_router(health.router, tags=["health"])
router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(users.router, prefix="/users", tags=["users"])
