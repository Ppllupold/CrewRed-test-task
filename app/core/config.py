from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Travel Planner"
    DATABASE_URL: str = "sqlite:///./travel_planner.db"
    DEBUG: bool = True
    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
