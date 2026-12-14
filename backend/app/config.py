from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str = "postgresql+asyncpg://tncn:tncn@localhost:5432/tncn"
    google_client_id: str = ""
    max_upload_bytes: int = 10 * 1024 * 1024
    max_import_rows: int = 10_000
    app_env: str = "development"
settings = Settings()
