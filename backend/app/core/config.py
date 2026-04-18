from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Legal Document Analyzer"
    database_url: str = "sqlite:///./data/legal_analyzer.db"
    uploads_dir: Path = Path("data/uploads")
    max_upload_size_mb: int = 15
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    use_transformer_summary: bool = False
    transformer_summary_model: str = "sshleifer/distilbart-cnn-12-6"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
settings.uploads_dir.mkdir(parents=True, exist_ok=True)
Path("data").mkdir(parents=True, exist_ok=True)

