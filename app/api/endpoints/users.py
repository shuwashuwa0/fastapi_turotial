from typing import Sequence

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession

from app.crud import user as crud_user
from app.database import get_session
from app.models.user import User, UserUpdate

router = APIRouter()

@router.get("/users", response_model=Sequence[User])
async def get_users(session: AsyncSession = Depends(get_session)):
    return await crud_user.get_users(session)

@router.post("/users", response_model=User, status_code=201)
async def create_user(user: User, session: AsyncSession = Depends(get_session)):
    return await crud_user.create_user(session, user)

@router.put("/users/{user_id}", response_model=User)
async def update_user(user_id: int, user_in: UserUpdate, session: AsyncSession = Depends(get_session)):
    updated_user = await crud_user.update_user(session, user_id, user_in.model_dump(exclude_unset=True))
    print(f"DEBUG: update_user called with id {user_id}") # これを追加
    if not updated_user:
        print("DEBUG: User not found branch executed") # これを追加
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

@router.delete("/users/{user_id}", status_code=204)
async def delete_user(user_id: int, session: AsyncSession = Depends(get_session)):
    deleted = await crud_user.delete_user(session, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
