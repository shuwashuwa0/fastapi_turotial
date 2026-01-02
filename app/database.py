from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from .config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=True)

async def get_session():  # pragma: no cover
    async with AsyncSession(engine) as session:
        yield session
