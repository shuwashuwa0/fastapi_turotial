from fastapi import APIRouter
from .endpoints import ping, users

api_router = APIRouter()

api_router.include_router(ping.router)
api_router.include_router(users.router)