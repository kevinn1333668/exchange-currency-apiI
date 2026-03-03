from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str

    SECRET_KEY: str
    ALGORITHM: str
    API_URL: str
    TEST_DATABASE_URL: str

    @property
    def db_url(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:5432/database_project_1"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()