# backend/core/db.py
#
# Async SQLAlchemy setup.  In routes use the get_db dependency:
#
#   from core.db import get_db
#   async def my_route(db: AsyncSession = Depends(get_db)): ...

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.pool import NullPool

from core.config import settings

engine = create_async_engine(
    settings.DATABASE_URL,
    poolclass=NullPool,  # avoid event-loop conflicts across threads/tasks
)

SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,  # critical for async — prevents lazy-load crashes
)

Base = declarative_base()


async def get_db():
    """FastAPI dependency that yields an async database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        await db.close()
