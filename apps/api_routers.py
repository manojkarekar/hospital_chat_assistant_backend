from fastapi import APIRouter
from apps.auth.api_routers import auth_api
from pydantic.v1 import BaseSettings


class Settings(BaseSettings):
    API_PRIFIX : str = '/api'
    class Config:
        env_file = ".env"

settings = Settings()
api_routers = APIRouter(
    prefix=settings.API_PRIFIX
)

api_routers.include_router(auth_api)