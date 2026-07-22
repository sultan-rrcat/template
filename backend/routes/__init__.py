# backend/routes/__init__.py
# Import the v1 router so app.py only needs one include.
from routes.v1 import router as v1_router

__all__ = ["v1_router"]
