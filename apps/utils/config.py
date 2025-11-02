from pydantic.v1 import BaseSettings


class Settings(BaseSettings):
    APP_NAME : str = "Chat_Assistant"
    APP_VERSION : str = "0.0.1"
    DATABASE_URL : str
    API_PRIFIX : str = '/api'
    
    class Config:
        env_file = ".env"

settings = Settings()