# backend/app.py
#
# Entry point for the FastAPI application.
# Run locally:  python backend/app.py
# Run with uvicorn directly:  uvicorn app:app --reload  (from inside backend/)

from contextlib import asynccontextmanager
from fastapi import FastAPI

from core.config import settings
from core.logging import setup_logging
from core.middleware import register_middleware
from core.exceptions import register_exception_handlers
from routes import v1_router


# ── Logger ─────────────────────────────────────────────────────────────────
logger = setup_logging()


# ── Lifespan ───────────────────────────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown logic.

    Startup:
    - Add DB table creation here if not using Alembic migrations.
    - Start any background workers / schedulers.

    Shutdown:
    - Gracefully stop background workers.
    """
    logger.info("Starting %s …", settings.APP_NAME)

    # ── STARTUP ──────────────────────────────────────────────────────────
    # Uncomment to auto-create tables on first run (dev only):
    # from core.db import engine, Base
    # from models import user  # noqa: F401 — ensure model is registered
    # async with engine.begin() as conn:
    #     await conn.run_sync(Base.metadata.create_all)

    yield  # ←——— application runs here ———→

    # ── SHUTDOWN ──────────────────────────────────────────────────────────
    logger.info("Shutting down %s …", settings.APP_NAME)


# ── Application factory ──────────────────────────────────────────────────────
app = FastAPI(
    title=settings.APP_NAME,
    description="Generated from sultan-rrcat/template",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

register_middleware(app)
register_exception_handlers(app)

app.include_router(v1_router, prefix=settings.API_PREFIX)


# ── Dev server ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8080,
        reload=True,
        log_level="info",
    )
