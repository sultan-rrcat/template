# backend/routes/v1/health.py
from fastapi import APIRouter

router = APIRouter()


@router.get("/health", summary="Health check")
async def health_check():
    """Returns 200 OK — used by Docker health checks and load balancers."""
    return {"status": "healthy"}
