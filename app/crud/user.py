from typing import Sequence

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.user import User

async def get_user(session: AsyncSession, id: int) -> User | None:
    return await session.get(User, id)

async def get_users(session: AsyncSession) -> Sequence[User]:
    statement = select(User)
    result = await session.exec(statement)
    return result.all()

async def create_user(session: AsyncSession, user: User) -> User:
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user

async def update_user(session: AsyncSession, id: int, user_in: dict) -> User | None:
    db_user = await get_user(session, id)
    if db_user is None:
        return None
    for field, value in user_in.items():
        setattr(db_user, field, value)
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    return db_user

async def delete_user(session: AsyncSession, id: int) -> bool:
    db_user = await get_user(session, id)
    if db_user is None:
        return False
    await session.delete(db_user)
    await session.commit()
    return True
