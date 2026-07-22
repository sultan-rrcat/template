# backend/schemas/common.py
#
# Generic Pydantic schemas reused across routes.

from pydantic import BaseModel


class MessageResponse(BaseModel):
    """Simple acknowledgement response."""
    message: str


class ErrorResponse(BaseModel):
    """Standard error envelope."""
    detail: str
