# backend/routes/v1/auth.py
#
# Minimal JWT auth endpoints — swap the in-memory store for a real DB.
# POST /api/v1/auth/register  → create user
# POST /api/v1/auth/login     → returns access token

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr

from core.security import get_password_hash, verify_password, create_access_token

router = APIRouter()

# ── Schemas ─────────────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ── In-memory store (replace with DB calls) ────────────────────────────────
_users: dict[str, str] = {}  # email -> hashed_password


# ── Endpoints ───────────────────────────────────────────────────────────────

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(body: RegisterRequest):
    if body.email in _users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Email already registered"
        )
    _users[body.email] = get_password_hash(body.password)
    return {"message": "User created successfully"}


@router.post("/login", response_model=TokenResponse)
async def login(body: LoginRequest):
    hashed = _users.get(body.email)
    if not hashed or not verify_password(body.password, hashed):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )
    token = create_access_token({"sub": body.email, "email": body.email})
    return TokenResponse(access_token=token)
